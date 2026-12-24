"""
Chance-o-Meter: Tariff Change Prediction Engine

Predicts probability of tariff changes using:
- Federal Register activity monitoring
- Political/economic indicators
- Historical patterns
- LLM-based news sentiment analysis
"""

import json
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from dataclasses import dataclass
import httpx

from src.feeds.regulatory_feeds import RegulatoryFeedService


@dataclass
class ChangePrediction:
    """Prediction of tariff change probability."""
    hts_code: str
    country_of_origin: str
    time_horizon_days: int
    probability: float  # 0.0 to 1.0
    confidence: float  # 0.0 to 1.0
    expected_change: Dict[str, float]  # {min_increase, max_increase, likely_increase}
    signals: List[Dict]  # List of signals driving prediction


@dataclass
class TariffChangeHistory:
    """Historical tariff change data for pattern matching."""
    
    def get_changes_for_month(
        self,
        hts_code: str,
        country_of_origin: str,
        month: int
    ) -> List[Dict]:
        """
        Get historical tariff changes for specific month.
        
        Args:
            hts_code: HTS code to check
            country_of_origin: Country of origin
            month: Month (1-12)
            
        Returns:
            List of historical changes
        """
        # Placeholder - would query historical database
        return []
    
    def get_average_increase(
        self,
        hts_code: str,
        country_of_origin: str
    ) -> float:
        """
        Get average tariff increase for HTS code + country.
        
        Returns:
            Average increase as decimal (e.g., 0.15 for 15%)
        """
        # Placeholder - would calculate from historical data
        return 0.10  # Default 10% increase


class ChanceOMeter:
    """
    Predicts probability of tariff changes for HTS codes/trade corridors.
    
    Uses:
    - Federal Register activity monitoring
    - Political/economic indicators
    - Historical patterns
    - LLM-based news analysis
    """
    
    def __init__(self, llm_router, regulatory_feeds: Optional[RegulatoryFeedService] = None):
        """
        Initialize Chance-o-Meter.
        
        Args:
            llm_router: FleetRouter instance for LLM calls
            regulatory_feeds: RegulatoryFeedService for data feeds
        """
        self.llm = llm_router
        self.feeds = regulatory_feeds or RegulatoryFeedService()
        self.historical_data = TariffChangeHistory()
        
        # Baseline volatility (from historical data)
        self.baseline_volatility = self._calculate_baseline_volatility()
    
    def _calculate_baseline_volatility(self) -> float:
        """
        Calculate baseline volatility from historical data.
        
        Returns:
            Baseline probability of change (e.g., 0.05 for 5%)
        """
        # Placeholder - would calculate from historical data
        # For now, use 5% as baseline (tariffs change ~5% of the time per month)
        return 0.05
    
    async def predict_change_probability(
        self,
        hts_code: str,
        country_of_origin: str,
        time_horizon_days: int = 30
    ) -> ChangePrediction:
        """
        Predict probability of tariff change for HTS code + country.
        
        Args:
            hts_code: HTS code to predict
            country_of_origin: Country of origin
            time_horizon_days: Prediction horizon (30/60/90 days)
            
        Returns:
            ChangePrediction with probability, confidence, and signals
        """
        
        signals = []
        probability = self.baseline_volatility
        
        # Signal 1: Federal Register activity
        fr_activity = await self._check_federal_register_activity(hts_code, country_of_origin)
        if fr_activity["proposed_rules"] > 0:
            probability += 0.15
            signals.append({
                "type": "federal_register",
                "strength": "high",
                "detail": f"{fr_activity['proposed_rules']} proposed rules affect this HTS code"
            })
        
        # Signal 2: Recent executive orders
        eoa = await self._check_recent_executive_orders(country_of_origin)
        if eoa["count"] > 0:
            probability += 0.10 * eoa["count"]
            signals.append({
                "type": "executive_orders",
                "strength": "medium",
                "detail": f"{eoa['count']} executive orders on trade in last 90 days"
            })
        
        # Signal 3: Trade investigation announcements
        investigations = await self._check_trade_investigations(hts_code, country_of_origin)
        if investigations:
            probability += 0.20
            signals.append({
                "type": "trade_investigation",
                "strength": "high",
                "detail": f"Active {investigations[0]['type']} investigation"
            })
        
        # Signal 4: Import volume surge
        volume_surge = await self._check_import_volume_surge(hts_code, country_of_origin)
        if volume_surge > 0.30:  # 30% increase
            probability += 0.10
            signals.append({
                "type": "import_volume",
                "strength": "medium",
                "detail": f"Import volume up {volume_surge:.0%} in last 90 days"
            })
        
        # Signal 5: Political indicators
        political_signals = await self._check_political_indicators(country_of_origin)
        probability += political_signals["score"]
        if political_signals["score"] > 0:
            signals.append({
                "type": "political",
                "strength": "low",
                "detail": political_signals["detail"]
            })
        
        # Signal 6: Historical patterns
        historical_pattern = self._check_historical_patterns(hts_code, country_of_origin)
        if historical_pattern["seasonal_risk"]:
            probability += 0.05
            signals.append({
                "type": "historical",
                "strength": "low",
                "detail": historical_pattern["detail"]
            })
        
        # Signal 7: LLM-based news analysis
        news_analysis = await self._analyze_news_sentiment(hts_code, country_of_origin)
        if news_analysis["risk_score"] > 0.7:
            probability += 0.10
            signals.append({
                "type": "news_sentiment",
                "strength": "medium",
                "detail": news_analysis["summary"]
            })
        
        # Cap probability at 1.0
        probability = min(probability, 1.0)
        
        # Calculate confidence based on signal strength
        confidence = self._calculate_confidence(signals)
        
        # Estimate expected change
        expected_change = await self._estimate_expected_change(hts_code, country_of_origin, signals)
        
        return ChangePrediction(
            hts_code=hts_code,
            country_of_origin=country_of_origin,
            time_horizon_days=time_horizon_days,
            probability=probability,
            confidence=confidence,
            expected_change=expected_change,
            signals=signals
        )
    
    async def _check_federal_register_activity(
        self,
        hts_code: str,
        country_of_origin: str
    ) -> Dict[str, int]:
        """
        Check Federal Register for proposed rules affecting HTS code.
        
        Returns:
            Dict with 'proposed_rules' count
        """
        
        # Search Federal Register for documents mentioning this HTS code
        response = await self.feeds.client.get(
            "https://www.federalregister.gov/api/v1/documents.json",
            params={
                "conditions[term]": hts_code,
                "conditions[type][]": "proposed_rule",
                "conditions[publication_date][gte]": (
                    datetime.now() - timedelta(days=90)
                ).strftime("%Y-%m-%d"),
                "limit": 10
            }
        )
        
        if response.status_code != 200:
            return {"proposed_rules": 0}
        
        data = response.json()
        return {"proposed_rules": len(data.get("results", []))}
    
    async def _check_recent_executive_orders(self, country_of_origin: str) -> Dict[str, int]:
        """
        Check for recent executive orders on trade with country.
        
        Returns:
            Dict with 'count' of executive orders
        """
        
        # Search for executive orders mentioning the country
        response = await self.feeds.client.get(
            "https://www.federalregister.gov/api/v1/documents.json",
            params={
                "conditions[term]": f"executive order {country_of_origin} trade",
                "conditions[type][]": "presidential_document",
                "conditions[publication_date][gte]": (
                    datetime.now() - timedelta(days=90)
                ).strftime("%Y-%m-%d"),
                "limit": 10
            }
        )
        
        if response.status_code != 200:
            return {"count": 0}
        
        data = response.json()
        return {"count": len(data.get("results", []))}
    
    async def _check_trade_investigations(
        self,
        hts_code: str,
        country_of_origin: str
    ) -> List[Dict]:
        """
        Check for active trade investigations (Section 232, Section 301, etc.).
        
        Returns:
            List of active investigations
        """
        
        # Search for investigation announcements
        response = await self.feeds.client.get(
            "https://www.federalregister.gov/api/v1/documents.json",
            params={
                "conditions[term]": f"investigation {country_of_origin} trade",
                "conditions[type][]": "notice",
                "conditions[publication_date][gte]": (
                    datetime.now() - timedelta(days=180)
                ).strftime("%Y-%m-%d"),
                "limit": 10
            }
        )
        
        if response.status_code != 200:
            return []
        
        data = response.json()
        investigations = []
        
        for doc in data.get("results", []):
            title = doc.get("title", "").lower()
            if "section 232" in title:
                investigations.append({"type": "Section 232", "document": doc["document_number"]})
            elif "section 301" in title:
                investigations.append({"type": "Section 301", "document": doc["document_number"]})
            elif "anti-dumping" in title:
                investigations.append({"type": "Anti-Dumping", "document": doc["document_number"]})
        
        return investigations
    
    async def _check_import_volume_surge(
        self,
        hts_code: str,
        country_of_origin: str
    ) -> float:
        """
        Check if import volume has surged recently.
        
        Returns:
            Surge percentage (e.g., 0.30 for 30% increase)
        """
        
        # Placeholder - would query USITC DataWeb API for volume data
        # For now, return 0 (no surge detected)
        return 0.0
    
    async def _check_political_indicators(self, country_of_origin: str) -> Dict:
        """
        Check political indicators that might suggest tariff changes.
        
        Returns:
            Dict with 'score' (0.0 to 0.1) and 'detail'
        """
        
        # Placeholder - would analyze:
        # - Election cycles
        # - Trade deficit announcements
        # - Congressional hearings
        
        # For now, return baseline
        return {"score": 0.0, "detail": "No elevated political indicators"}
    
    def _check_historical_patterns(
        self,
        hts_code: str,
        country_of_origin: str
    ) -> Dict[str, any]:
        """
        Check if historical patterns suggest seasonal tariff changes.
        
        Returns:
            Dict with 'seasonal_risk' (bool) and 'detail'
        """
        
        # Check if this HTS code had tariff changes in same month last year
        last_year_changes = self.historical_data.get_changes_for_month(
            hts_code,
            country_of_origin,
            month=datetime.now().month - 12
        )
        
        if last_year_changes:
            return {
                "seasonal_risk": True,
                "detail": f"Tariff changes occurred in this month {last_year_changes[0]['year']}"
            }
        
        return {"seasonal_risk": False, "detail": "No historical pattern detected"}
    
    async def _analyze_news_sentiment(
        self,
        hts_code: str,
        country_of_origin: str
    ) -> Dict[str, any]:
        """
        Use LLM to analyze news for tariff-related sentiment.
        
        Returns:
            Dict with 'risk_score' (0.0 to 1.0), 'summary', and 'key_events'
        """
        
        prompt = f"""
        Analyze recent news about trade policy between the US and {country_of_origin}.
        Focus on:
        - Tariff announcements or proposals affecting HTS {hts_code}
        - Trade investigations or disputes
        - Political statements about trade
        - Industry complaints about imports
        
        Return JSON with:
        {{
            "risk_score": 0.0 to 1.0,
            "summary": "brief summary of key risks",
            "key_events": ["event1", "event2"]
        }}
        """
        
        try:
            response = await self.llm.complete(prompt)
            return json.loads(response)
        except Exception as e:
            # Fallback if LLM fails
            return {
                "risk_score": 0.5,
                "summary": "Unable to analyze news sentiment",
                "key_events": []
            }
    
    def _calculate_confidence(self, signals: List[Dict]) -> float:
        """
        Calculate confidence based on signal strength and agreement.
        
        High confidence:
        - Multiple strong signals (Federal Register + trade investigation)
        - Signals agree (all pointing toward higher tariffs)
        
        Low confidence:
        - Only weak signals (political indicators alone)
        - Signals disagree (mixed indicators)
        """
        
        strong_signals = [s for s in signals if s["strength"] == "high"]
        medium_signals = [s for s in signals if s["strength"] == "medium"]
        weak_signals = [s for s in signals if s["strength"] == "low"]
        
        if len(strong_signals) >= 2:
            return 0.90
        elif len(strong_signals) >= 1 and len(medium_signals) >= 2:
            return 0.80
        elif len(medium_signals) >= 3:
            return 0.70
        elif len(medium_signals) >= 1 and len(weak_signals) >= 2:
            return 0.60
        else:
            return 0.50  # Baseline confidence
    
    async def _estimate_expected_change(
        self,
        hts_code: str,
        country_of_origin: str,
        signals: List[Dict]
    ) -> Dict[str, float]:
        """
        Estimate what the tariff change might be if it occurs.
        
        Uses:
        - Historical precedent (similar HTS codes, similar signals)
        - Current tariff levels (headroom for increases)
        - Political rhetoric (e.g., "25% tariffs" statements)
        """
        
        # Get current duty rate
        duty_info = await self.feeds.lookup_duty_rate(hts_code, country_of_origin)
        current_rate = duty_info.total_rate
        
        # Check for political statements about specific tariff levels
        political_target_rate = self._extract_political_target_rate(signals)
        
        if political_target_rate:
            return {
                "min_increase": 0.05,  # 5% minimum
                "max_increase": political_target_rate - current_rate,
                "likely_increase": (political_target_rate - current_rate) * 0.7  # 70% of stated target
            }
        
        # Fall back to historical average
        historical_avg_increase = self.historical_data.get_average_increase(
            hts_code,
            country_of_origin
        )
        
        return {
            "min_increase": 0.0,
            "max_increase": historical_avg_increase * 1.5,
            "likely_increase": historical_avg_increase
        }
    
    def _extract_political_target_rate(self, signals: List[Dict]) -> Optional[float]:
        """
        Extract target tariff rate from political statements.
        
        Example: "We will impose 25% tariffs on Chinese goods"
        
        Returns:
            Target rate as decimal (e.g., 0.25 for 25%) or None
        """
        
        # Placeholder - would use LLM to extract from news signals
        # For now, return None
        return None