# Regulatory Data Feeds

Real-time monitoring of tariff changes, HTS revisions, and trade policy signals.

## Data Sources

### 1. USITC HTS API
**Endpoint:** `https://hts.usitc.gov/reststop`

**Capabilities:**
- HTS classification lookup
- Duty rate calculation
- Revision tracking

**Endpoints:**
- `/reststop/search?query={term}` - Search HTS articles
- `/reststop/exportList?start={n}&end={m}&format=json` - Export HTS data
- `/reststop/export?htsno={code}&format=json` - Get specific HTS code

### 2. Federal Register API
**Endpoint:** `https://www.federalregister.gov/api/v1`

**Capabilities:**
- Monitor tariff-related regulations
- Track Section 301/232/IEEPA changes
- Detect trade investigations

**Key Agencies:**
- `trade-representative-office-of-the-united-states` (USTR)
- `customs-and-border-protection` (CBP)
- `international-trade-administration` (ITA)

**Rate Limits:** 1,000 requests/hour per IP

### 3. USITC DataWeb API
**Endpoint:** `https://datawebws.usitc.gov/dataweb/api/v2`

**Capabilities:**
- Import/export trade statistics
- Country-of-origin data
- Volume and value trends

**Authentication:** Requires free account + API key (6-month validity)

### 4. CBP CROSS Rulings API
**Endpoint:** `https://rulings.cbp.gov/api`

**Capabilities:**
- Search binding rulings
- Classification precedents
- Audit risk assessment

## Implementation

```python
from src.feeds.regulatory_feeds import RegulatoryFeedService

# Initialize service
feeds = RegulatoryFeedService()

# Monitor for tariff changes
changes = await feeds.monitor_changes()

# Look up duty rate
duty_info = await feeds.lookup_duty_rate("8471.30.0100", "CN")

# Sync HTS database
await feeds.sync_hts_database()
```

## Caching Strategy

- HTS database cached locally (SQLite)
- Synced weekly or on revision updates
- Federal Register polled daily
- CBP rulings checked weekly

## Update Frequency

| Source | Frequency | Trigger |
|--------|-----------|---------|
| USITC HTS | Weekly | Revision publication |
| Federal Register | Daily | New documents |
| DataWeb | Monthly | Census Bureau publication |
| CBP Rulings | Weekly | New rulings |