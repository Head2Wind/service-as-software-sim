# Customs-as-a-Service: Real Data Feed Architecture

## Overview

To broker customs clearance effectively in a volatile tariff environment, we need:
1. **Real-time regulatory data feeds** from official sources
2. **HTS classification engine** with live tariff rates
3. **Change anticipation system** ("chance-o-meter") that predicts tariff changes
4. **Automated compliance monitoring** for customer shipments

---

## 1. Official Regulatory Data Sources

### A. USITC HTS REST API (Primary Source)
**Endpoint:** `https://hts.usitc.gov/reststop`

**Capabilities:**
- Search HTS articles by keyword/phrase
- Export tariff articles in JSON format
- Get current duty rates for 8-digit HTS codes
- Access revision history

**Key Endpoints:**
```
GET /reststop/search?query={term}
  → Returns up to 100 tariff articles matching search

GET /reststop/exportList?start={n}&end={m}&format=json
  → Export range of HTS articles

GET /reststop/export?htsno={code}&format=json
  → Export specific HTS code
```

**Use Cases:**
- Real-time HTS classification lookup
- Duty rate calculation for customer imports
- Monitoring HTS revision changes (Revision 21 released Oct 2026)

**Rate Limits:** Unknown (test needed)  
**Authentication:** None (public API)  
**Update Frequency:** Daily (when HTS revisions are published)

---

### B. USITC DataWeb API (Trade Statistics)
**Endpoint:** `https://datawebws.usitc.gov/dataweb/api/v2`

**Capabilities:**
- Import/export trade statistics by HTS code
- Country-of-origin data
- Volume and value trends
- Historical tariff data

**Key Endpoints:**
```
GET /savedQuery/getAllSavedQueries
  → Retrieve user's saved queries

POST /query/{queryId}
  → Execute saved query and return data
```

**Authentication Required:** 
- Free account at `https://dataweb.usitc.gov/sign-in`
- API key valid for 6 months (must regenerate)
- Bearer token authentication

**Use Cases:**
- Market analysis for customers (what are others importing?)
- Trade volume trends by product category
- Identifying tariff arbitrage opportunities

**Rate Limits:** Unknown  
**Update Frequency:** Monthly (Census Bureau publishes trade stats)

---

### C. Federal Register API (Policy Change Monitoring)
**Endpoint:** `https://www.federalregister.gov/api/v1`

**Capabilities:**
- Search Federal Register documents
- Filter by agency (USTR, CBP, Commerce, Trade Representative)
- Filter by document type (notices, rules, proposed rules)
- Get full text and metadata

**Key Endpoints:**
```
GET /documents.json?conditions[term]={query}
  → Search for documents

GET /documents.json?conditions[agencies][]={agency}&conditions[type][]={type}
  → Filter by agency and document type

GET /documents/{document_number}.json
  → Get specific document
```

**Authentication:** None (public API)  
**Rate Limits:** 1,000 requests/hour per IP  
**Update Frequency:** Daily (Federal Register publishes daily)

**Use Cases:**
- Monitor Section 301/232/IEEPA tariff changes
- Track proposed tariff modifications
- Detect trade agreement announcements
- Monitor CBP rulings and guidance

**Key Agencies to Monitor:**
- `trade-representative-office-of-the-united-states` (USTR)
- `customs-and-border-protection` (CBP)
- `international-trade-administration` (ITA)
- `international-trade-commission` (USITC)

---

### D. CBP CROSS Rulings API (Classification Precedents)
**Endpoint:** `https://rulings.cbp.gov/api`

**Capabilities:**
- Search CBP binding rulings
- Get classification decisions by HTS code
- Access ruling history and citations

**Key Endpoints:**
```
GET /ruling/{ruling_id}
  → Get specific ruling (e.g., N326219, H301619)

GET /search?hts={code}&status={status}
  → Search rulings by HTS code
```

**Authentication:** None (public API)  
**Rate Limits:** Unknown  
**Update Frequency:** Weekly (CBP publishes rulings)

**Use Cases:**
- Validate HTS classifications against CBP precedents
- Build classification confidence scores
- Identify audit risks (rulings that were revoked/modified)

---

### E. USASpending API (Budget/Policy Signals)
**Endpoint:** `https://www.usaspending.gov/api`

**Capabilities:**
- Federal spending data
- Grant/contract awards
- Agency budget allocations

**Use Cases:**
- Detect trade enforcement funding changes
- Monitor customs infrastructure investment
- Identify trade facilitation programs

**Authentication:** None (public API)  
**Rate Limits:** Unknown

---

## 2. Third-Party Aggregators (Optional)

### A. Apify US Tariff HTS Duty Radar
**Endpoint:** `https://apify.com/pwag/us-tariff-duty-radar`

**Capabilities:**
- HTS duty lookup
- Section 301/232 alert radar
- CBP CROSS ruling analyzer
- UK Global Tariff comparison

**Use Cases:**
- Quick prototyping
- Cross-reference official sources
- Multi-jurisdiction comparison

**Cost:** Pay-per-use (Apify pricing)

---

## 3. Data Feed Integration Architecture

### Real-Time Feed Service

```python
# src/feeds/regulatory_feeds.py

class RegulatoryFeedService:
    """
    Aggregates data from multiple regulatory sources.
    
    Responsibilities:
    - Poll Federal Register for tariff changes
    - Sync HTS database from USITC API
    - Monitor CBP rulings for classification updates
    - Cache data locally for fast lookups
    """
    
    def __init__(self):
        self.hts_api = USITCHTSAPI()
        self.federal_register_api = FederalRegisterAPI()
        self.dataweb_api = DataWebAPI()  # Requires API key
        self.cbp_cross_api = CBPCROSSAPI()
        
        self.cache = HTSCache()  # Local SQLite cache
        self.watchlist = TariffWatchlist()  # Customer-specific HTS codes
    
    async def monitor_changes(self):
        """
        Poll Federal Register daily for tariff-related documents.
        
        Returns:
            List[TariffChange] with HTS codes affected, effective dates, duty changes
        """
        documents = await self.federal_register_api.search(
            agencies=["trade-representative-office-of-the-united-states",
                      "customs-and-border-protection"],
            terms=["tariff", "HTS", "Section 301", "Section 232", "IEEPA"],
            date_range="last_7_days"
        )
        
        changes = []
        for doc in documents:
            # Extract HTS codes from document
            hts_codes = self.extract_hts_codes(doc.text)
            
            # Check if customer is affected
            affected_customers = self.watchlist.find_affected(hts_codes)
            
            if affected_customers:
                changes.append(TariffChange(
                    document_id=doc.document_number,
                    effective_date=doc.effective_date,
                    hts_codes=hts_codes,
                    duty_change=self.calculate_duty_change(doc),
                    affected_customers=affected_customers
                ))
        
        return changes
    
    async def sync_hts_database(self):
        """
        Sync HTS database from USITC API.
        
        Runs weekly (or on-demand when HTS revision is published).
        """
        # Get current HTS revision
        revision = await self.hts_api.get_current_revision()
        
        if revision != self.cache.get_revision():
            # New revision available, sync
            hts_data = await self.hts_api.export_all()
            self.cache.update(hts_data)
            
            # Notify customers of affected HTS codes
            self.notify_revision_changes(revision)
    
    async def lookup_duty_rate(self, hts_code: str, country_of_origin: str):
        """
        Get current duty rate for HTS code + country.
        
        Includes:
        - Base duty rate
        - Section 301 tariffs
        - Section 232 tariffs
        - IEEPA/reciprocal tariffs
        - Free trade agreement eligibility
        """
        hts_entry = self.cache.get(hts_code)
        
        if not hts_entry:
            # Not in cache, fetch from API
            hts_entry = await self.hts_api.lookup(hts_code)
        
        # Apply additional tariffs
        duty_rate = hts_entry.base_rate
        additional_tariffs = []
        
        # Check for Section 301 (China tariffs)
        if country_of_origin == "CN":
            section_301 = self.get_section_301_rate(hts_code)
            if section_301:
                additional_tariffs.append(("Section 301", section_301))
        
        # Check for Section 232 (steel/aluminum)
        if hts_code.startswith("72") or hts_code.startswith("76"):
            section_232 = self.get_section_232_rate(hts_code)
            if section_232:
                additional_tariffs.append(("Section 232", section_232))
        
        # Check for IEEPA/reciprocal tariffs
        ieeva = self.get_ieeva_rate(country_of_origin)
        if ieeva:
            additional_tariffs.append(("IEEPA", ieeva))
        
        # Check for FTA eligibility
        fta = self.check_fta_eligibility(hts_code, country_of_origin)
        if fta:
            duty_rate = 0  # Free trade agreement
        
        return {
            "hts_code": hts_code,
            "country_of_origin": country_of_origin,
            "base_rate": duty_rate,
            "additional_tariffs": additional_tariffs,
            "total_rate": duty_rate + sum(tariff[1] for tariff in additional_tariffs),
            "fta_eligible": fta is not None,
            "last_updated": hts_entry.last_updated
        }
    
    def extract_hts_codes(self, text: str) -> List[str]:
        """
        Extract HTS codes from Federal Register document text.
        
        Pattern: 8-digit codes like 8471.30.0100 or 6-digit like 8471.30
        """
        import re
        
        # Match 8-digit HTS codes (with optional dots)
        pattern = r'\b\d{4}\.\d{2}\.\d{4}\b|\b\d{4}\.\d{2}\b'
        matches = re.findall(pattern, text)
        
        return list(set(matches))  # Deduplicate
```

---

## 4. The "Chance-o-Meter" — Tariff Change Prediction Engine

### Concept

The "chance-o-meter" estimates the probability that tariffs will change in the next 30/60/90 days for specific HTS codes or trade corridors. This helps customers:
- **Anticipate changes** before they happen
- **Adjust sourcing strategies** proactively
- **Budget for duty increases** before they hit
- **Identify arbitrage opportunities** (tariff exclusions, FTA eligibility)

### Data Signals for Prediction

**1. Federal Register Activity**
- Proposed rules in comment period → Higher probability of change
- Recent executive orders on trade → Increased volatility
- Trade investigation announcements (Section 232, Section 301)

**2. Political Indicators**
- Election cycles (trade policy often shifts)
- Trade deficit announcements (trigger for tariffs)
- Bilateral/multilateral trade negotiations
- Congressional hearings on trade

**3. Economic Indicators**
- Domestic industry complaints (anti-dumping petitions)
- Currency fluctuations (affects trade balance)
- Import volume surges (can trigger safeguard tariffs)

**4. Historical Patterns**
- Seasonal tariff changes (e.g., agricultural tariffs before harvest)
- Anniversary of trade agreements (renegotiation periods)
- Previous tariff escalation patterns

### Implementation

```python
# src/prediction/chance_o_meter.py

class ChanceOMeter:
    """
    Predicts probability of tariff changes for HTS codes/trade corridors.
    
    Uses:
    - Federal Register activity monitoring
    - Political/economic indicators
    - Historical patterns
    - LLM-based news analysis
    """
    
    def __init__(self, llm_router):
        self.llm = llm_router
        self.regulatory_feeds = RegulatoryFeedService()
        self.historical_data = TariffChangeHistory()
        
        # Baseline volatility (from historical data)
        self.baseline_volatility = self.calculate_baseline_volatility()
    
    async def predict_change_probability(
        self,
        hts_code: str,
        country_of_origin: str,
        time_horizon_days: int = 30
    ) -> ChangePrediction:
        """
        Predict probability of tariff change for HTS code + country.
        
        Returns:
            ChangePrediction with:
            - probability: 0.0 to 1.0
            - confidence: 0.0 to 1.0
            - expected_change: duty rate change (if occurs)
            - signals: list of signals driving the prediction
        """
        
        signals = []
        probability = self.baseline_volatility
        
        # Signal 1: Federal Register activity
        fr_activity = await self.check_federal_register_activity(hts_code, country_of_origin)
        if fr_activity["proposed_rules"] > 0:
            probability += 0.15
            signals.append({
                "type": "federal_register",
                "strength": "high",
                "detail": f"{fr_activity['proposed_rules']} proposed rules affect this HTS code"
            })
        
        # Signal 2: Recent executive orders
        eoa = await self.check_recent_executive_orders(country_of_origin)
        if eoa["count"] > 0:
            probability += 0.10 * eoa["count"]
            signals.append({
                "type": "executive_orders",
                "strength": "medium",
                "detail": f"{eoa['count']} executive orders on trade in last 90 days"
            })
        
        # Signal 3: Trade investigation announcements
        investigations = await self.check_trade_investigations(hts_code, country_of_origin)
        if investigations:
            probability += 0.20
            signals.append({
                "type": "trade_investigation",
                "strength": "high",
                "detail": f"Active {investigations[0]['type']} investigation"
            })
        
        # Signal 4: Import volume surge
        volume_surge = await self.check_import_volume_surge(hts_code, country_of_origin)
        if volume_surge > 0.30:  # 30% increase
            probability += 0.10
            signals.append({
                "type": "import_volume",
                "strength": "medium",
                "detail": f"Import volume up {volume_surge:.0%} in last 90 days"
            })
        
        # Signal 5: Political indicators
        political_signals = await self.check_political_indicators(country_of_origin)
        probability += political_signals["score"]
        if political_signals["score"] > 0:
            signals.append({
                "type": "political",
                "strength": "low",
                "detail": political_signals["detail"]
            })
        
        # Signal 6: Historical patterns
        historical_pattern = self.check_historical_patterns(hts_code, country_of_origin)
        if historical_pattern["seasonal_risk"]:
            probability += 0.05
            signals.append({
                "type": "historical",
                "strength": "low",
                "detail": historical_pattern["detail"]
            })
        
        # LLM-based news analysis
        news_analysis = await self.analyze_news_sentiment(hts_code, country_of_origin)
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
        confidence = self.calculate_confidence(signals)
        
        # Estimate expected change
        expected_change = self.estimate_expected_change(hts_code, country_of_origin, signals)
        
        return ChangePrediction(
            hts_code=hts_code,
            country_of_origin=country_of_origin,
            time_horizon_days=time_horizon_days,
            probability=probability,
            confidence=confidence,
            expected_change=expected_change,
            signals=signals
        )
    
    async def analyze_news_sentiment(self, hts_code: str, country_of_origin: str):
        """
        Use LLM to analyze news for tariff-related sentiment.
        
        Prompt:
            "Analyze recent news about trade policy between the US and {country_of_origin}.
             Focus on:
             - Tariff announcements or proposals
             - Trade investigations or disputes
             - Political statements about trade
             - Industry complaints about imports
             
             Return a risk score (0.0 to 1.0) and a summary of key risks."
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
        
        response = await self.llm.complete(prompt)
        return json.loads(response)
    
    def check_historical_patterns(self, hts_code: str, country_of_origin: str):
        """
        Check if historical patterns suggest seasonal tariff changes.
        
        Examples:
        - Agricultural tariffs before harvest season
        - Steel/aluminum tariffs during election years
        - Trade agreement renegotiation anniversaries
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
        
        return {"seasonal_risk": False}
    
    def calculate_confidence(self, signals: List[Dict]) -> float:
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
    
    def estimate_expected_change(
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
        current_rate = self.regulatory_feeds.lookup_duty_rate(hts_code, country_of_origin)
        
        # Check for political statements about specific tariff levels
        political_target_rate = self.extract_political_target_rate(signals)
        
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
```

---

## 5. Customer Alert System

```python
# src/alerts/tariff_alerts.py

class TariffAlertSystem:
    """
    Sends real-time alerts to customers about:
    - Tariff changes affecting their imports
    - Predicted tariff changes (chance-o-meter)
    - HTS revision updates
    - Duty drawback opportunities
    """
    
    def __init__(self, regulatory_feeds: RegulatoryFeedService, chance_o_meter: ChanceOMeter):
        self.feeds = regulatory_feeds
        self.predictor = chance_o_meter
        self.alert_history = AlertHistory()
    
    async def check_customer_portfolio(self, customer: Customer):
        """
        Check all HTS codes in customer's portfolio for changes/risks.
        
        Runs daily for all active customers.
        """
        
        alerts = []
        
        for hts_code in customer.hts_codes:
            # Check for actual tariff changes
            changes = await self.feeds.monitor_changes()
            for change in changes:
                if hts_code in change.hts_codes:
                    alerts.append(Alert(
                        customer_id=customer.id,
                        type="tariff_change",
                        severity="critical",
                        hts_code=hts_code,
                        message=f"Tariff change effective {change.effective_date}",
                        details=change
                    ))
            
            # Check for predicted changes
            prediction = await self.predictor.predict_change_probability(
                hts_code=hts_code,
                country_of_origin=customer.primary_origin_country,
                time_horizon_days=60
            )
            
            if prediction.probability > 0.50:
                alerts.append(Alert(
                    customer_id=customer.id,
                    type="predicted_change",
                    severity="warning",
                    hts_code=hts_code,
                    message=f"{prediction.probability:.0%} chance of tariff change in next 60 days",
                    details=prediction
                ))
        
        # Send alerts
        for alert in alerts:
            await self.send_alert(customer, alert)
    
    async def send_alert(self, customer: Customer, alert: Alert):
        """
        Send alert via email, SMS, or dashboard notification.
        """
        
        # Check if we've already sent this alert (deduplication)
        if self.alert_history.was_sent(customer.id, alert.hts_code, alert.type):
            return
        
        # Send based on customer preference
        if customer.alert_preference == "email":
            await self.send_email_alert(customer, alert)
        elif customer.alert_preference == "sms":
            await self.send_sms_alert(customer, alert)
        else:
            await self.send_dashboard_notification(customer, alert)
        
        # Record in history
        self.alert_history.record(alert)
```

---

## 6. Implementation Roadmap

### Phase 1: Data Feed Integration (Week 1-2)
- [ ] Implement USITC HTS API client
- [ ] Implement Federal Register API client
- [ ] Set up DataWeb API account + key
- [ ] Build local HTS cache (SQLite)
- [ ] Create HTS code extraction logic

### Phase 2: Chance-o-Meter (Week 3-4)
- [ ] Build historical tariff change database
- [ ] Implement signal detection (Federal Register, political, economic)
- [ ] Integrate LLM for news sentiment analysis
- [ ] Build prediction model
- [ ] Validate predictions against historical data

### Phase 3: Alert System (Week 5-6)
- [ ] Build customer portfolio tracking
- [ ] Implement daily portfolio checks
- [ ] Build alert delivery system (email, SMS, dashboard)
- [ ] Add alert deduplication logic

### Phase 4: Simulation Integration (Week 7-8)
- [ ] Integrate real feeds into simulation
- [ ] Test with historical data
- [ ] Build customer dashboard
- [ ] Generate demo scenarios

---

## 7. Cost Estimates

### API Costs
- **USITC HTS API**: Free (public)
- **USITC DataWeb API**: Free (requires account)
- **Federal Register API**: Free (public)
- **CBP CROSS API**: Free (public)
- **LLM Fleet**: Already available (GPU fleet at 10.11.12.175)

### Infrastructure Costs
- **Database** (SQLite → PostgreSQL): $0-$50/month
- **Hosting** (for real-time feeds): $50-$200/month
- **Email/SMS** (for alerts): $20-$100/month

**Total Monthly Cost**: $70-$350/month (excluding LLM fleet)

---

## 8. Competitive Advantage

With real regulatory feeds + chance-o-meter, we can offer:

1. **Proactive Alerts**: Customers know about tariff changes BEFORE they happen
2. **Accurate Duty Calculation**: Real-time rates, not stale tables
3. **Classification Confidence**: CBP ruling validation + AI classification
4. **Duty Drawback Recovery**: Automated identification of refund opportunities
5. **Sourcing Optimization**: Predict tariff changes to advise on supplier shifts

**This is the moat.** Flexport has some of this, but they're focused on enterprise. We're building for mid-market importers who are drowning in tariff chaos.