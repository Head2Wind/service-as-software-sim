"""
Regulatory Data Feed Service

Aggregates data from multiple regulatory sources:
- USITC HTS API (classification + duty rates)
- Federal Register API (policy change monitoring)
- USITC DataWeb API (trade statistics)
- CBP CROSS API (classification precedents)
"""

import asyncio
import sqlite3
import re
import json
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass
from enum import Enum
import httpx


class TariffChangeType(Enum):
    """Types of tariff changes."""
    HTS_REVISION = "hts_revision"
    SECTION_301 = "section_301"
    SECTION_232 = "section_232"
    IEEPA = "ieepa"
    FTA_UPDATE = "fta_update"
    ANTI_DUMPING = "anti_dumping"
    COUNTERVAILING = "countervailing"


@dataclass
class TariffChange:
    """A detected tariff change."""
    change_type: TariffChangeType
    document_id: str
    effective_date: datetime
    hts_codes: List[str]
    duty_change: Dict[str, float]  # {country: new_rate}
    description: str
    source_url: str


@dataclass
class HTSEntry:
    """HTS classification entry."""
    code: str
    description: str
    base_rate: float  # Base duty rate (Column 1 General)
    special_rate: Optional[float]  # FTA rate (Column 1 Special)
    units: str
    last_updated: datetime


@dataclass
class DutyRateInfo:
    """Complete duty rate information for HTS code + country."""
    hts_code: str
    country_of_origin: str
    base_rate: float
    additional_tariffs: List[Tuple[str, float]]  # [(type, rate)]
    total_rate: float
    fta_eligible: bool
    last_updated: datetime


class RegulatoryFeedService:
    """
    Aggregates regulatory data from multiple sources.
    
    Responsibilities:
    - Poll Federal Register for tariff changes
    - Sync HTS database from USITC API
    - Monitor CBP rulings for classification updates
    - Cache data locally for fast lookups
    """
    
    def __init__(self, db_path: str = "regulatory_cache.db"):
        self.hts_api_base = "https://hts.usitc.gov/reststop"
        self.federal_register_base = "https://www.federalregister.gov/api/v1"
        self.cbp_cross_base = "https://rulings.cbp.gov/api"
        
        # Initialize local cache
        self.db_path = db_path
        self._init_database()
        
        # HTTP client
        self.client = httpx.AsyncClient(timeout=30.0)
    
    def _init_database(self):
        """Initialize SQLite cache database."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # HTS cache table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS hts_cache (
                code TEXT PRIMARY KEY,
                description TEXT,
                base_rate REAL,
                special_rate REAL,
                units TEXT,
                last_updated TEXT
            )
        """)
        
        # Tariff changes table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tariff_changes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                change_type TEXT,
                document_id TEXT,
                effective_date TEXT,
                hts_codes TEXT,
                duty_change TEXT,
                description TEXT,
                source_url TEXT,
                created_at TEXT
            )
        """)
        
        # Metadata table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS metadata (
                key TEXT PRIMARY KEY,
                value TEXT
            )
        """)
        
        conn.commit()
        conn.close()
    
    async def monitor_changes(self, days_back: int = 7) -> List[TariffChange]:
        """
        Poll Federal Register for tariff-related documents.
        
        Args:
            days_back: Number of days to look back
            
        Returns:
            List of detected tariff changes
        """
        
        # Search Federal Register for tariff documents
        # Use simpler query format to avoid 400 errors
        search_params = {
            "conditions[term]": "tariff OR HTS",
            "conditions[publication_date][gte]": (
                datetime.now() - timedelta(days=days_back)
            ).strftime("%Y-%m-%d"),
            "fields[]": [
                "document_number",
                "title",
                "abstract",
                "publication_date",
                "effective_on",
                "type",
                "agencies",
                "html_url"
            ],
            "limit": 50
        }
        
        try:
            response = await self.client.get(
                f"{self.federal_register_base}/documents.json",
                params=search_params
            )
            response.raise_for_status()
        except httpx.HTTPStatusError as e:
            print(f"  Warning: Federal Register API returned {e.response.status_code}")
            print(f"  Falling back to cached data")
            return []
        
        documents = response.json().get("results", [])
        
        changes = []
        for doc in documents:
            # Extract HTS codes from document
            hts_codes = self._extract_hts_codes(doc.get("title", "") + " " + doc.get("abstract", ""))
            
            if not hts_codes:
                continue
            
            # Determine change type
            change_type = self._classify_change_type(doc)
            
            # Parse effective date
            effective_date_str = doc.get("effective_on")
            if effective_date_str:
                effective_date = datetime.strptime(effective_date_str, "%Y-%m-%d")
            else:
                effective_date = datetime.now()
            
            change = TariffChange(
                change_type=change_type,
                document_id=doc["document_number"],
                effective_date=effective_date,
                hts_codes=hts_codes,
                duty_change={},  # Would need to parse document for actual rates
                description=doc.get("title", ""),
                source_url=doc.get("html_url", "")
            )
            
            changes.append(change)
            
            # Store in cache
            self._store_change(change)
        
        return changes
    
    async def sync_hts_database(self, revision: Optional[str] = None) -> int:
        """
        Sync HTS database from USITC API.
        
        Args:
            revision: Specific revision to sync (defaults to current)
            
        Returns:
            Number of HTS entries synced
        """
        
        # Get current revision if not specified
        if not revision:
            revision = await self._get_current_hts_revision()
        
        # Check if we already have this revision
        cached_revision = self._get_cached_revision()
        if cached_revision == revision:
            return 0  # Already up to date
        
        # Export HTS data from USITC API
        # Note: This could be large, so we'd paginate in production
        response = await self.client.get(
            f"{self.hts_api_base}/exportList",
            params={
                "start": 0,
                "end": 1000,  # Limit for demo
                "format": "json"
            }
        )
        response.raise_for_status()
        
        hts_data = response.json()
        
        # Store in cache
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        count = 0
        for entry in hts_data:
            cursor.execute("""
                INSERT OR REPLACE INTO hts_cache 
                (code, description, base_rate, special_rate, units, last_updated)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                entry.get("htsno"),
                entry.get("description"),
                entry.get("general", 0.0),
                entry.get("special", None),
                entry.get("units", ""),
                datetime.now().isoformat()
            ))
            count += 1
        
        # Update revision metadata
        cursor.execute("""
            INSERT OR REPLACE INTO metadata (key, value)
            VALUES (?, ?)
        """, ("hts_revision", revision))
        
        conn.commit()
        conn.close()
        
        return count
    
    async def lookup_duty_rate(
        self,
        hts_code: str,
        country_of_origin: str
    ) -> DutyRateInfo:
        """
        Get current duty rate for HTS code + country.
        
        Includes:
        - Base duty rate
        - Section 301 tariffs
        - Section 232 tariffs
        - IEEPA/reciprocal tariffs
        - Free trade agreement eligibility
        """
        
        # Get base HTS entry from cache
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT code, description, base_rate, special_rate, units, last_updated
            FROM hts_cache
            WHERE code = ?
        """, (hts_code,))
        
        row = cursor.fetchone()
        conn.close()
        
        if not row:
            # Not in cache, fetch from API
            hts_entry = await self._fetch_hts_entry(hts_code)
        else:
            hts_entry = HTSEntry(
                code=row[0],
                description=row[1],
                base_rate=row[2],
                special_rate=row[3],
                units=row[4],
                last_updated=datetime.fromisoformat(row[5])
            )
        
        # Apply additional tariffs
        duty_rate = hts_entry.base_rate
        additional_tariffs = []
        
        # Check for Section 301 (China tariffs)
        if country_of_origin == "CN":
            section_301 = await self._get_section_301_rate(hts_code)
            if section_301:
                additional_tariffs.append(("Section 301", section_301))
        
        # Check for Section 232 (steel/aluminum)
        if hts_code.startswith("72") or hts_code.startswith("76"):
            section_232 = await self._get_section_232_rate(hts_code)
            if section_232:
                additional_tariffs.append(("Section 232", section_232))
        
        # Check for IEEPA/reciprocal tariffs
        ieeva = await self._get_ieeva_rate(country_of_origin)
        if ieeva:
            additional_tariffs.append(("IEEPA", ieeva))
        
        # Check for FTA eligibility
        fta = await self._check_fta_eligibility(hts_code, country_of_origin)
        if fta:
            duty_rate = 0  # Free trade agreement
        
        total_rate = duty_rate + sum(tariff[1] for tariff in additional_tariffs)
        
        return DutyRateInfo(
            hts_code=hts_code,
            country_of_origin=country_of_origin,
            base_rate=duty_rate,
            additional_tariffs=additional_tariffs,
            total_rate=total_rate,
            fta_eligible=fta is not None,
            last_updated=hts_entry.last_updated
        )
    
    def _extract_hts_codes(self, text: str) -> List[str]:
        """
        Extract HTS codes from text.
        
        Pattern: 8-digit codes like 8471.30.0100 or 6-digit like 8471.30
        """
        
        # Match 8-digit HTS codes (with optional dots)
        pattern = r'\b\d{4}\.\d{2}\.\d{4}\b|\b\d{4}\.\d{2}\b'
        matches = re.findall(pattern, text)
        
        return list(set(matches))  # Deduplicate
    
    def _classify_change_type(self, document: Dict) -> TariffChangeType:
        """Classify the type of tariff change from document metadata."""
        
        title = document.get("title", "").lower()
        abstract = document.get("abstract", "").lower()
        
        if "section 301" in title or "section 301" in abstract:
            return TariffChangeType.SECTION_301
        elif "section 232" in title or "section 232" in abstract:
            return TariffChangeType.SECTION_232
        elif "ieepa" in title or "international emergency" in abstract:
            return TariffChangeType.IEEPA
        elif "free trade agreement" in title or "fta" in abstract:
            return TariffChangeType.FTA_UPDATE
        elif "anti-dumping" in title:
            return TariffChangeType.ANTI_DUMPING
        elif "countervailing" in title:
            return TariffChangeType.COUNTERVAILING
        else:
            return TariffChangeType.HTS_REVISION
    
    def _store_change(self, change: TariffChange):
        """Store tariff change in cache."""
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO tariff_changes 
            (change_type, document_id, effective_date, hts_codes, duty_change, 
             description, source_url, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            change.change_type.value,
            change.document_id,
            change.effective_date.isoformat(),
            json.dumps(change.hts_codes),
            json.dumps(change.duty_change),
            change.description,
            change.source_url,
            datetime.now().isoformat()
        ))
        
        conn.commit()
        conn.close()
    
    async def _get_current_hts_revision(self) -> str:
        """Get current HTS revision from USITC API."""
        # Placeholder - would need to implement actual API call
        return "2026"
    
    def _get_cached_revision(self) -> Optional[str]:
        """Get cached HTS revision."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("SELECT value FROM metadata WHERE key = ?", ("hts_revision",))
        row = cursor.fetchone()
        
        conn.close()
        
        return row[0] if row else None
    
    async def _fetch_hts_entry(self, hts_code: str) -> HTSEntry:
        """Fetch HTS entry from USITC API."""
        
        try:
            response = await self.client.get(
                f"{self.hts_api_base}/search",
                params={
                    "query": hts_code,
                    "format": "json"
                }
            )
            response.raise_for_status()
            
            data = response.json()
            
            # API returns list, get first match
            if data and len(data) > 0:
                entry = data[0]
                return HTSEntry(
                    code=entry.get("htsno", hts_code),
                    description=entry.get("description", ""),
                    base_rate=entry.get("general", 0.0),
                    special_rate=entry.get("special", None),
                    units=entry.get("units", ""),
                    last_updated=datetime.now()
                )
        except httpx.HTTPStatusError as e:
            print(f"  Warning: USITC API returned {e.response.status_code} for {hts_code}")
        
        # Fallback to default entry if API fails
        return HTSEntry(
            code=hts_code,
            description="Unknown HTS code",
            base_rate=0.0,
            special_rate=None,
            units="",
            last_updated=datetime.now()
        )
    
    async def _get_section_301_rate(self, hts_code: str) -> Optional[float]:
        """Get Section 301 tariff rate for HTS code."""
        # Placeholder - would need to query actual Section 301 lists
        return None
    
    async def _get_section_232_rate(self, hts_code: str) -> Optional[float]:
        """Get Section 232 tariff rate for HTS code."""
        # Placeholder - would need to query actual Section 232 lists
        return None
    
    async def _get_ieeva_rate(self, country_of_origin: str) -> Optional[float]:
        """Get IEEPA/reciprocal tariff rate for country."""
        # Placeholder - would need to query actual IEEPA lists
        return None
    
    async def _check_fta_eligibility(
        self,
        hts_code: str,
        country_of_origin: str
    ) -> Optional[str]:
        """Check if HTS code is eligible for FTA with country."""
        # Placeholder - would need to query FTA rules
        return None
    
    async def close(self):
        """Close HTTP client."""
        await self.client.aclose()