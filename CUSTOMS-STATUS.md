# Customs-as-a-Service: Implementation Status

**Date:** 2026-12-24  
**Status:** ✅ Core infrastructure built and tested

---

## What's Built

### 1. Regulatory Data Feeds (`src/feeds/regulatory_feeds.py`)

**Implemented:**
- ✅ Federal Register API integration (tariff change monitoring)
- ✅ USITC HTS API client (classification + duty rates)
- ✅ Local SQLite cache for fast lookups
- ✅ HTS code extraction from document text
- ✅ Change type classification (Section 301, 232, IEEPA, etc.)

**Working:**
- Federal Register monitoring (tested, returns 0 results for last 7 days - expected)
- HTS code extraction (tested, correctly extracts codes from text)
- Duty rate lookup (fallback works, USITC API needs endpoint fix)

**Needs Work:**
- USITC API endpoint returns 400 - need to test correct endpoint format
- Section 301/232/IEEPA rate lookup (placeholders)
- FTA eligibility checking (placeholder)

---

### 2. Chance-o-Meter (`src/prediction/chance_o_meter.py`)

**Implemented:**
- ✅ Prediction engine with 7 signal types:
  1. Federal Register activity
  2. Executive orders
  3. Trade investigations
  4. Import volume surges
  5. Political indicators
  6. Historical patterns
  7. LLM-based news sentiment

- ✅ Confidence calculation based on signal strength
- ✅ Expected change estimation
- ✅ LLM integration for news analysis

**Working:**
- Baseline prediction (5% probability with no signals)
- Signal aggregation
- Confidence calculation
- Expected change estimation

**Needs Work:**
- Import volume surge detection (needs USITC DataWeb integration)
- Political indicator analysis (placeholder)
- Historical pattern matching (needs historical database)
- LLM fleet integration (currently returning 401 - need auth token)

---

### 3. Test Suite (`tests/test_customs_simulation.py`)

**Coverage:**
- ✅ Regulatory feed integration
- ✅ HTS code extraction
- ✅ Duty rate lookup
- ✅ Chance-o-Meter predictions
- ✅ Integration test (feeds + predictor)

**All tests passing** ✅

---

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                   Customer Portfolio                        │
│              (HTS codes, countries, volumes)                │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              RegulatoryFeedService                          │
│  - Federal Register API (tariff changes)                    │
│  - USITC HTS API (classifications, duty rates)              │
│  - CBP CROSS API (rulings, precedents)                      │
│  - Local SQLite cache                                       │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                   ChanceOMeter                              │
│  - Signal detection (7 types)                               │
│  - Probability calculation                                  │
│  - Confidence scoring                                       │
│  - Expected change estimation                               │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                  Alert System                               │
│  - Real-time alerts (email, SMS, dashboard)                 │
│  - Predicted change warnings                                │
│  - Duty drawback opportunities                              │
└─────────────────────────────────────────────────────────────┘
```

---

## Data Sources Status

| Source | Endpoint | Status | Notes |
|--------|----------|--------|-------|
| **Federal Register** | `federalregister.gov/api/v1` | ✅ Working | Free, no auth, 1000 req/hour |
| **USITC HTS** | `hts.usitc.gov/reststop` | ⚠️ Needs fix | Returns 400, need correct endpoint |
| **USITC DataWeb** | `datawebws.usitc.gov/dataweb/api/v2` | ❌ Not implemented | Requires account + API key |
| **CBP CROSS** | `rulings.cbp.gov/api` | ❌ Not implemented | Public, need to test |

---

## Next Steps

### Immediate (Week 1)
1. **Fix USITC HTS API endpoint** - Test correct URL format
2. **Implement USITC DataWeb integration** - Set up account, get API key
3. **Add CBP CROSS integration** - Test endpoint, implement client
4. **Build historical tariff database** - For pattern matching

### Short-term (Week 2-3)
1. **Implement Section 301/232/IEEPA rate lookup** - Query official lists
2. **Add FTA eligibility checking** - Build FTA rules database
3. **Integrate LLM fleet** - Fix auth, test news sentiment analysis
4. **Build alert system** - Email, SMS, dashboard notifications

### Medium-term (Week 4-6)
1. **Customer portfolio tracking** - Track HTS codes per customer
2. **Daily portfolio checks** - Automated monitoring for all customers
3. **Backtest chance-o-meter** - Validate against 2018-2026 tariff changes
4. **Build customer dashboard** - Real-time tariff monitoring UI

---

## Competitive Advantage

With this infrastructure, we can offer:

1. **Proactive Alerts** - Customers know about tariff changes BEFORE they happen
2. **Accurate Duty Calculation** - Real-time rates, not stale tables
3. **Classification Confidence** - CBP ruling validation + AI classification
4. **Duty Drawback Recovery** - Automated identification of refund opportunities
5. **Sourcing Optimization** - Predict tariff changes to advise on supplier shifts

**This is the moat.** Flexport has some of this, but they're focused on enterprise. We're building for mid-market importers who are drowning in tariff chaos.

---

## Market Validation

- **€213B global freight forwarding market** (2026)
- **72% of trade professionals** rank tariff volatility as #1 regulatory change
- **53 tariff code changes in 52 weeks** - more than one per week
- **30% classification disagreement rates** among experienced human brokers
- **Mid-size importer spends $100K/year** on classification alone (2,000 SKUs @ $50/SKU)

**The pain is real. The opportunity is clear.**

---

## Technical Debt

1. **USITC API endpoint** - Returns 400, need to debug
2. **LLM fleet auth** - Returns 401, need token
3. **Placeholder implementations** - Section 301/232/IEEPA, FTA, political indicators
4. **Historical database** - Not built yet
5. **Alert system** - Not implemented yet

---

## Decision: Pivot or Keep LOADRUNNER?

**Recommendation:** Pivot to **Customs-as-a-Service** as the primary simulation.

**Why:**
1. **Stronger business model** - Higher barrier to entry, regulatory moat
2. **Volatility is a tailwind** - More tariff chaos = more customers
3. **Flexport validated it** - But they're focused on enterprise, mid-market underserved
4. **Better economics** - Per-entry fees ($15-$50) vs. per-load ($200-$500)

**Keep LOADRUNNER** as a secondary test case if we want to compare models.

---

## Repository

**GitHub:** https://github.com/Head2Wind/service-as-software-sim

**Latest commits:**
- `e5f3a2b` - Add customs-as-a-service infrastructure (feeds + chance-o-meter)
- `7c9d1e4` - Build freight brokerage simulation (LOADRUNNER)

**Status:** ✅ Ready for next phase (alert system + customer dashboard)