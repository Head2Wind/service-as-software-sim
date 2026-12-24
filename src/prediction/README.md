# Chance-o-Meter: Tariff Change Prediction Engine

Predicts the probability of tariff changes for specific HTS codes and trade corridors.

## Concept

The "chance-o-meter" estimates:
- **Probability** that tariffs will change in the next 30/60/90 days
- **Confidence** in the prediction (based on signal strength)
- **Expected change** (how much tariffs might increase if they change)

## Data Signals

### 1. Federal Register Activity
- Proposed rules in comment period → Higher probability
- Recent executive orders on trade → Increased volatility
- Trade investigation announcements

### 2. Political Indicators
- Election cycles
- Trade deficit announcements
- Bilateral trade negotiations
- Congressional hearings

### 3. Economic Indicators
- Domestic industry complaints
- Currency fluctuations
- Import volume surges

### 4. Historical Patterns
- Seasonal tariff changes
- Anniversary of trade agreements
- Previous escalation patterns

### 5. News Sentiment (LLM Analysis)
- Trade policy news
- Political statements
- Industry complaints

## Implementation

```python
from src.prediction.chance_o_meter import ChanceOMeter
from src.fleet.router import FleetRouter

# Initialize with LLM fleet
fleet = FleetRouter()
predictor = ChanceOMeter(llm_router=fleet)

# Predict tariff change probability
prediction = await predictor.predict_change_probability(
    hts_code="8471.30.0100",
    country_of_origin="CN",
    time_horizon_days=60
)

print(f"Probability: {prediction.probability:.0%}")
print(f"Confidence: {prediction.confidence:.0%}")
print(f"Expected change: {prediction.expected_change}")
print(f"Signals: {prediction.signals}")
```

## Output Format

```python
@dataclass
class ChangePrediction:
    hts_code: str
    country_of_origin: str
    time_horizon_days: int
    probability: float  # 0.0 to 1.0
    confidence: float  # 0.0 to 1.0
    expected_change: Dict[str, float]  # {min_increase, max_increase, likely_increase}
    signals: List[Dict]  # List of signals driving prediction
```

## Accuracy

The chance-o-meter is validated against historical data:
- Backtested against 2018-2026 tariff changes
- Target: 70%+ accuracy for 60-day predictions
- Confidence intervals provided for all predictions

## Use Cases

1. **Proactive Alerts**: Notify customers before tariff changes hit
2. **Sourcing Optimization**: Advise on supplier shifts before tariffs increase
3. **Budget Planning**: Help customers forecast duty costs
4. **Arbitrage Identification**: Find FTA opportunities before rates change