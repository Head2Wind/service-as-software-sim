# Virtual World Economy Simulation

## Overview

The Virtual World Economy Simulation models a realistic global trade environment for testing the Customs-as-a-Service business model. It simulates:

- **Trade flows**: Import shipments with realistic product mix, origin countries, and values
- **Tariff volatility**: Historical tariff events (Section 301, 232, IEEPA) based on 2020-2026 patterns
- **Customs processing**: AI-powered classification, duty calculation, audit detection
- **Market dynamics**: Seasonality, trade realignment, supply chain shifts

## Key Features

### 1. Historical Trade Patterns (2020-2026)

Modeled from real-world events:
- **2020-2021**: Pandemic supply chain disruption
- **2022-2023**: Inflation, shipping cost spikes
- **2024-2026**: Tariff volatility, trade realignment

Tariff volatility index (higher = more tariff changes):
```
2020: 0.3  # Pandemic disruption
2021: 0.4  # Supply chain issues
2022: 0.5  # Inflation, shipping costs
2023: 0.6  # Trade realignment
2024: 0.8  # Tariff volatility peak
2025: 0.9  # Continued volatility
2026: 0.7  # Stabilization
```

### 2. Realistic Importer Profiles

50 mid-market importers with:
- Annual revenue: $10M-$500M
- SKU count: 1,000-10,000
- Product mix: Electronics, machinery, consumer goods, industrial supplies
- Compliance score: 0.6-0.95
- Monthly shipments: 5-100
- Origin countries: CN, MX, DE, JP, KR, TW, IT, GB

### 3. Customs Processing Simulation

- **AI classification**: 95% accuracy target (vs. 70% industry average)
- **Duty calculation**: Based on HTS code + origin country + tariff events
- **Audit detection**: 5% baseline, 20% for misclassifications
- **Duty drawback**: 5% of duty paid recovered

### 4. Fleet Integration (LLM-Powered)

Uses the LLM fleet for:
- **Classification**: HTS code assignment (qwen3.8-27b-64k)
- **Tariff prediction**: Chance-o-meter with Federal Register API
- **News sentiment**: Market trend analysis
- **Market analysis**: Trade policy sentiment

## Running the Simulation

### Basic Simulation (No Fleet)

```bash
python src/main.py --mode world_economy --months 12
```

### Fleet-Integrated Simulation

```bash
python src/main.py --mode fleet_simulation --months 12
```

### Direct Simulation

```bash
# Basic world economy
python src/economy/world_economy.py --months 12

# Fleet-integrated
python src/economy/fleet_simulation.py --months 12
```

## Simulation Output

### Economic Metrics

- **Total shipments**: Number of trade flows simulated
- **Total value**: Total shipment value (USD)
- **Total duty paid**: Total customs duties paid
- **Duty drawback recovered**: 5% of duty paid
- **Classification accuracy**: AI classification success rate
- **Audit rate**: Percentage of shipments flagged for audit

### Business Metrics

- **Revenue**: Per-entry pricing ($15-$50, avg $35)
- **Costs**: LLM inference ($0.50/entry) + human brokers (5% edge cases @ $150)
- **Gross profit**: Revenue - Costs
- **Gross margin**: Gross profit / Revenue

### Fleet Stats (Fleet-Integrated Mode)

- **Total calls**: Number of LLM fleet API calls
- **By task**: Classification, tariff prediction, market analysis
- **By model**: Usage per fleet model
- **Errors**: Fleet API errors

## Architecture

```
┌─────────────────────────────────────────┐
│  Virtual World Economy                  │
│  (50 importers, 12 months)              │
└───────────────┬─────────────────────────┘
                │
                ▼
┌─────────────────────────────────────────┐
│  Trade Flow Generation                  │
│  - Product mix (based on importer)      │
│  - Origin country selection             │
│  - Value/weight distribution            │
└───────────────┬─────────────────────────┘
                │
                ▼
┌─────────────────────────────────────────┐
│  Customs Processing                     │
│  - AI classification (95% accuracy)     │
│  - Duty calculation                     │
│  - Audit detection                      │
└───────────────┬─────────────────────────┘
                │
                ▼
┌─────────────────────────────────────────┐
│  Tariff Event Simulation                │
│  - Section 301 (China)                  │
│  - Section 232 (steel/aluminum)         │
│  - FTA (Mexico/Canada)                  │
└───────────────┬─────────────────────────┘
                │
                ▼
┌─────────────────────────────────────────┐
│  Metrics Calculation                    │
│  - Economic metrics                     │
│  - Business metrics                     │
│  - Fleet stats (if integrated)          │
└─────────────────────────────────────────┘
```

## Historical Data Sources

Tariff volatility patterns modeled from:
- USTR Federal Register notices (2020-2026)
- Section 301 China tariff actions
- Section 232 national security investigations
- IEEPA emergency powers declarations
- FTA implementations (USMCA, etc.)

## Use Cases

### 1. Business Model Validation

Test whether the Customs-as-a-Service unit economics work:
- Per-entry pricing ($15-$50) vs. costs
- Classification accuracy requirements
- Edge case handling (5% requiring human brokers)

### 2. Tariff Volatility Stress Testing

Simulate high-volatility scenarios:
- 2024-2025 peak volatility (0.8-0.9 index)
- Multiple simultaneous tariff events
- Impact on classification accuracy

### 3. Fleet Capability Testing

Verify LLM fleet performance for:
- HTS classification accuracy
- Tariff change prediction
- News sentiment analysis

## Expected Results

### Baseline (12 months, 50 importers)

- **Total shipments**: ~50,000-100,000
- **Total value**: $500M-$2B
- **Classification accuracy**: 95% (AI) vs. 70% (industry)
- **Gross margin**: 60-70% (per-entry pricing)

### High Volatility (12 months, 2025 index)

- **Tariff events**: 3-5 major changes
- **Audit rate**: 8-12% (vs. 5% baseline)
- **Classification errors**: 3-5% (vs. 2% baseline)

## Future Enhancements

1. **Real API Integration**: Connect to USITC DataWeb, Federal Register API
2. **Machine Learning**: Train models on historical trade data
3. **Multi-Year Simulation**: Model 2020-2026 trade patterns
4. **Competitor Simulation**: Model competitor pricing/accuracy
5. **Regulatory Change Detection**: Integrate chance-o-meter predictions

## Related Documentation

- [Regulatory Data Architecture](../docs/regulatory-data-architecture.md)
- [Chance-o-Meter](../src/prediction/README.md)
- [Customs Architecture Visualization](../docs/customs-architecture.html)

## License

MIT License - see LICENSE file for details