#!/bin/bash
# run_and_export.sh - Run simulation and auto-export metrics to Grafana

set -e

MODE=${1:-fleet}
MONTHS=${2:-12}
SCENARIO=${3:-baseline}

echo "=========================================="
echo "Simulation + Auto-Export Pipeline"
echo "=========================================="
echo "Mode: $MODE"
echo "Months: $MONTHS"
echo "Scenario: $SCENARIO"
echo ""

# Run simulation
echo "🚀 Running simulation..."
PYTHONPATH=B:/repos/service-as-software-sim python src/main.py --mode $MODE --scenario $SCENARIO --months $MONTHS

# Find latest simulation file
LATEST=$(ls -t simulations/*.json | head -1)
echo ""
echo "📁 Latest simulation file: $LATEST"

# Export metrics
echo ""
echo "📊 Exporting metrics to InfluxDB..."
PYTHONPATH=B:/repos/service-as-software-sim python src/metrics/exporter.py "$LATEST" --mode auto

echo ""
echo "✅ Pipeline complete!"
echo "📈 View dashboard: http://localhost:3000/d/customs-sim-dashboard"
