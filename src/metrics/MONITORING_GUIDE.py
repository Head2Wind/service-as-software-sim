"""
Simulation Monitoring - Complete Usage Guide

This guide covers all aspects of monitoring your customs simulation with Grafana.
"""

print("""
# Simulation Monitoring - Complete Guide

## Overview

You now have a complete monitoring stack for your customs simulation:
- **InfluxDB**: Time-series database storing simulation metrics
- **Grafana**: Dashboard for visualizing metrics
- **Alerting**: Notifications when metrics breach thresholds
- **Live Streaming**: Real-time metrics during simulation runs

## Quick Start

### 1. Verify Setup
```bash
cd B:/repos/service-as-software-sim
PYTHONPATH=B:/repos/service-as-software-sim python src/metrics/setup_monitoring.py
```

### 2. Run a Simulation
```bash
# World economy simulation
PYTHONPATH=B:/repos/service-as-software-sim python src/main.py --mode world-economy --months 12

# Fleet simulation
PYTHONPATH=B:/repos/service-as-software-sim python src/main.py --mode fleet --months 12
```

### 3. Export Metrics to InfluxDB
```bash
# Auto-detect mode
PYTHONPATH=B:/repos/service-as-software-sim python src/metrics/exporter.py simulations/<file>.json --mode auto

# Or specify mode
PYTHONPATH=B:/repos/service-as-software-sim python src/metrics/exporter.py simulations/<file>.json --mode fleet
PYTHONPATH=B:/repos/service-as-software-sim python src/metrics/exporter.py simulations/<file>.json --mode world
```

### 4. View Dashboard
Open: http://localhost:3000/d/customs-sim-dashboard

## Available Scripts

### setup_monitoring.py
Checks dependencies, verifies services, and tests the data pipeline.

```bash
PYTHONPATH=B:/repos/service-as-software-sim python src/metrics/setup_monitoring.py
```

### exporter.py
Exports simulation results from JSON to InfluxDB.

```bash
# Auto-detect mode
python src/metrics/exporter.py simulations/fleet_economy_20261223_212831.json --mode auto

# Fleet mode
python src/metrics/exporter.py simulations/fleet_economy_20261223_212831.json --mode fleet

# World economy mode
python src/metrics/exporter.py simulations/world_economy_20261223_212831.json --mode world
```

### alerting.py
Sets up Grafana alerts for metric thresholds.

```bash
python src/metrics/alerting.py
```

**Alerts configured:**
- Classification accuracy < 90%
- Fleet errors > 5
- Gross margin < 70%

### live_streaming.py
Streams metrics to InfluxDB in real-time during simulation.

```bash
python src/metrics/live_streaming.py --mode world-economy
```

## Dashboard Panels

The Grafana dashboard includes:

1. **Total Fleet Calls** (gauge) - Number of LLM fleet calls
2. **Classification Confidence** (gauge) - Average confidence score (target: 90%+)
3. **Fleet Errors** (gauge) - Number of errors
4. **Fleet Performance Over Time** (timeseries) - Calls and errors over time
5. **Classification & Prediction Accuracy** (timeseries) - Accuracy trends
6. **Classifications Processed** (stat) - Total count

## Metrics Available in InfluxDB

### Fleet Simulation
- `fleet_stats`: total_calls, errors
- `fleet_classification`: confidence, count
- `tariff_prediction`: probability, count
- `market_sentiment`: sentiment_score

### World Economy Simulation
- `trade_volume`: value_usd, shipment_count, duty_paid, duty_drawback
- `classification_accuracy`: accuracy, audit_rate
- `financials`: revenue_usd, costs_usd, gross_margin
- `duty_calculations`: duty_rate, total_duty

## Setting Up Alerts in Grafana UI

1. Open Grafana: http://localhost:3000
2. Go to Alerting > Alert rules
3. Click "New alert rule"
4. Configure:
   - **Name**: e.g., "Classification Accuracy Low"
   - **Condition**: SELECT mean(accuracy) FROM classification_accuracy
   - **Threshold**: < 0.9
   - **Evaluate every**: 1m
   - **For**: 5m

## Troubleshooting

### Dashboard shows "No data"
1. Check time range (top-right) - set to "Last 24 hours" or "Last 7 days"
2. Verify data exists: `curl "http://localhost:8086/query?db=simulation&q=SHOW MEASUREMENTS"`
3. Check data source: Grafana > Configuration > Data sources > Simulation

### Export fails
1. Verify InfluxDB is running: `curl http://localhost:8086/health`
2. Check database exists: `curl "http://localhost:8086/query?q=SHOW DATABASES"`
3. Verify JSON file path is correct

### Grafana not loading
1. Check Grafana is running: `docker ps | grep grafana`
2. Restart: `docker restart grafana`
3. Check logs: `docker logs grafana`

## Advanced Usage

### Run Multiple Simulations and Track Trends

```bash
# Run simulation with different scenarios
for scenario in baseline optimistic pessimistic; do
    PYTHONPATH=B:/repos/service-as-software-sim python src/main.py --mode fleet --scenario $scenario
    python src/metrics/exporter.py simulations/latest.json --mode fleet
done
```

### Query Metrics Directly

```bash
# Get all measurements
curl "http://localhost:8086/query?db=simulation&q=SHOW MEASUREMENTS"

# Query specific metric
curl "http://localhost:8086/query?db=simulation&q=SELECT * FROM fleet_stats"

# Query with time filter
curl "http://localhost:8086/query?db=simulation&q=SELECT * FROM fleet_stats WHERE time > now() - 1h"
```

### Automate Export After Simulation

Create a wrapper script:

```bash
#!/bin/bash
# run_and_export.sh

MODE=${1:-fleet}
MONTHS=${2:-12}

# Run simulation
PYTHONPATH=B:/repos/service-as-software-sim python src/main.py --mode $MODE --months $MONTHS

# Find latest simulation file
LATEST=$(ls -t simulations/*.json | head -1)

# Export metrics
PYTHONPATH=B:/repos/service-as-software-sim python src/metrics/exporter.py $LATEST --mode auto

echo "✅ Simulation complete and metrics exported"
```

## File Structure

```
service-as-software-sim/
├── src/
│   ├── metrics/
│   │   ├── exporter.py          # Export JSON to InfluxDB
│   │   ├── alerting.py          # Grafana alert configuration
│   │   ├── live_streaming.py    # Real-time streaming
│   │   └── setup_monitoring.py  # Setup and verification
│   ├── main.py                  # Simulation CLI
│   ├── economy/                 # Simulation engines
│   └── fleet/                   # LLM fleet router
└── simulations/                 # Simulation output JSON files

home-automation/
└── grafana/
    └── provisioning/
        ├── datasources/
        │   └── simulation.yaml  # InfluxDB data source
        └── dashboards/
            └── json/
                └── simulation.json  # Grafana dashboard
```

## Next Steps

1. **Run simulations** with different scenarios to build historical data
2. **Set up alerts** in Grafana UI for critical thresholds
3. **Create additional dashboards** for specific metrics (e.g., financial performance)
4. **Integrate live streaming** into simulation runs for real-time monitoring
5. **Export data** to other systems (e.g., spreadsheets, reports)

## Support

- **Dashboard**: http://localhost:3000/d/customs-sim-dashboard
- **InfluxDB**: http://localhost:8086
- **Grafana Docs**: https://grafana.com/docs/
- **InfluxDB Docs**: https://docs.influxdata.com/
""")
