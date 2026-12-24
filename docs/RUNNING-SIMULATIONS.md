# How to Run the Simulations

## Quick Start (Recommended)

**One command runs simulation + exports to Grafana:**

```bash
cd B:/repos/service-as-software-sim
./run_and_export.sh
```

This runs a 12-month fleet simulation with baseline scenario and auto-exports metrics to InfluxDB.

**Then view results:**
- Open browser: `http://localhost:3000`
- Login: admin/admin
- Go to **Dashboards** → **Customs Simulation Dashboard** or **Customs Financial Performance**

---

## Custom Simulation Runs

### Run with custom parameters

```bash
./run_and_export.sh <MODE> <MONTHS> <SCENARIO>
```

**Arguments:**
- `MODE`: `freight`, `world-economy`, or `fleet` (default: `fleet`)
- `MONTHS`: Number of months to simulate (default: `12`)
- `SCENARIO`: Scenario name (default: `baseline`)

**Examples:**

```bash
# 6-month world economy simulation
./run_and_export.sh world-economy 6 baseline

# 12-month freight simulation with 1000 transactions
PYTHONPATH=B:/repos/service-as-software-sim python src/main.py --mode freight --transactions 1000

# 24-month fleet simulation with tariff volatility scenario
./run_and_export.sh fleet 24 tariff_volatility
```

---

## Simulation Modes

### 1. **Fleet Mode** (AI-Integrated) — RECOMMENDED
Uses real LLM fleet for classification and prediction.

```bash
./run_and_export.sh fleet 12 baseline
```

**What it does:**
- Simulates 12 months of customs operations
- Makes real LLM calls to classify shipments
- Predicts regulatory changes using Chance-o-Meter
- Exports metrics to Grafana in real-time

**Time:** ~5-10 minutes for 12 months
**Output:** ~33,000 shipments, 60+ LLM calls

### 2. **World Economy Mode** (Full Economic Simulation)
Simulates global trade without LLM calls.

```bash
./run_and_export.sh world-economy 12 baseline
```

**What it does:**
- Simulates 12 months of international trade
- Calculates duties, tariffs, trade agreements
- No LLM integration (faster, deterministic)

**Time:** ~1-2 minutes for 12 months
**Output:** ~33,000 shipments, financial projections

### 3. **Freight Mode** (Legacy LOADRUNNER)
Basic freight brokerage simulation.

```bash
PYTHONPATH=B:/repos/service-as-software-sim python src/main.py --mode freight --transactions 100
```

**What it does:**
- Simulates freight brokerage operations
- RFQ generation, quoting, booking
- No LLM integration

**Time:** ~30 seconds for 100 transactions
**Output:** Transaction metrics, margin analysis

---

## Available Scenarios

- `baseline` — Normal operations (default)
- `tariff_volatility` — High tariff change frequency
- `trade_war` — Aggressive tariff increases
- `ftas_expanded` — More free trade agreements

**Usage:**
```bash
./run_and_export.sh fleet 12 tariff_volatility
```

---

## Manual Simulation + Export

If you want more control, run simulation and export separately:

### Step 1: Run simulation

```bash
cd B:/repos/service-as-software-sim

# World economy simulation
PYTHONPATH=B:/repos/service-as-software-sim \
C:/Users/Ken/AppData/Local/Python/pythoncore-3.14-64/python.exe \
src/main.py --mode world-economy --scenario baseline --months 12

# Fleet simulation (with LLM calls)
PYTHONPATH=B:/repos/service-as-software-sim \
C:/Users/Ken/AppData/Local/Python/pythoncore-3.14-64/python.exe \
src/main.py --mode fleet --scenario baseline --months 12
```

**Output:** Simulation results saved to `simulations/results_<timestamp>.json`

### Step 2: Export metrics to InfluxDB

```bash
# Find latest simulation file
LATEST=$(ls -t simulations/*.json | head -1)

# Export to InfluxDB
PYTHONPATH=B:/repos/service-as-software-sim \
C:/Users/Ken/AppData/Local/Python/pythoncore-3.14-64/python.exe \
src/metrics/exporter.py "$LATEST" --mode auto
```

### Step 3: View in Grafana

Open `http://localhost:3000` and check:
- **Customs Simulation Dashboard**: Fleet performance, accuracy, errors
- **Customs Financial Performance**: Revenue, margins, costs

---

## Monitoring Setup

Before running simulations, ensure monitoring stack is running:

### Check services

```bash
PYTHONPATH=B:/repos/service-as-software-sim \
C:/Users/Ken/AppData/Local/Python/pythoncore-3.14-64/python.exe \
src/metrics/setup_monitoring.py
```

This verifies:
- ✅ InfluxDB running on port 8086
- ✅ Grafana running on port 3000
- ✅ Database `simulation` exists
- ✅ Datasource configured
- ✅ Dashboard provisioned

### Start services (if not running)

```bash
# Start InfluxDB
docker run -d -p 8086:8086 --name influxdb influxdb:2.7

# Start Grafana
docker run -d -p 3000:3000 --name grafana grafana/grafana:11.5.0
```

---

## Troubleshooting

### "ModuleNotFoundError: No module named 'src'"

**Problem:** PYTHONPATH not set

**Fix:**
```bash
export PYTHONPATH=B:/repos/service-as-software-sim
python src/main.py --mode fleet
```

Or use the wrapper script:
```bash
./run_and_export.sh
```

### "Connection refused" to InfluxDB

**Problem:** InfluxDB not running

**Fix:**
```bash
docker start influxdb
# or
docker run -d -p 8086:8086 --name influxdb influxdb:2.7
```

### Dashboard shows "No data"

**Problem:** Metrics not exported or time range too narrow

**Fix:**
1. Check simulation completed: `ls -lt simulations/`
2. Export metrics: `python src/metrics/exporter.py simulations/<file>.json --mode auto`
3. In Grafana, set time range to "Last 24 hours" or "Last 7 days"
4. Refresh dashboard

### LLM calls failing (fleet mode)

**Problem:** LLM fleet not accessible

**Fix:**
1. Check fleet health: `curl http://10.11.12.175:4010/health`
2. Verify network connectivity to GPU fleet
3. Fall back to world-economy mode (no LLM calls):
   ```bash
   ./run_and_export.sh world-economy 12 baseline
   ```

---

## Running Multiple Simulations

### Compare scenarios

```bash
# Baseline
./run_and_export.sh fleet 12 baseline

# Tariff volatility
./run_and_export.sh fleet 12 tariff_volatility

# Trade war
./run_and_export.sh fleet 12 trade_war
```

Each run saves to a new JSON file in `simulations/`. All metrics export to the same InfluxDB database, so you can compare in Grafana.

### Run overnight batch

```bash
# Create batch script
cat > run_batch.sh << 'EOF'
#!/bin/bash
for scenario in baseline tariff_volatility trade_war ftas_expanded; do
  echo "Running scenario: $scenario"
  ./run_and_export.sh fleet 12 $scenario
  sleep 10
done
EOF

chmod +x run_batch.sh
./run_batch.sh
```

---

## Advanced: Live Streaming

For real-time monitoring during simulation:

```bash
PYTHONPATH=B:/repos/service-as-software-sim \
C:/Users/Ken/AppData/Local/Python/pythoncore-3.14-64/python.exe \
src/metrics/live_streaming.py
```

This streams metrics to InfluxDB as the simulation runs. Open Grafana to watch in real-time.

---

## Quick Reference

| Command | What it does |
|---------|--------------|
| `./run_and_export.sh` | Run 12-month fleet simulation + export |
| `./run_and_export.sh world-economy 6 baseline` | Run 6-month world economy simulation |
| `./run_and_export.sh fleet 24 tariff_volatility` | Run 24-month fleet simulation with volatility |
| `python src/main.py --help` | Show all CLI options |
| `python src/metrics/setup_monitoring.py` | Verify monitoring stack |
| `python src/metrics/exporter.py <file> --mode auto` | Export simulation to InfluxDB |

---

## Next Steps

After running simulations:

1. **Review metrics in Grafana**: Check accuracy, margins, costs
2. **Compare scenarios**: Which scenario has best margins?
3. **Validate assumptions**: Does 77.1% gross margin hold?
4. **Identify gaps**: What needs production implementation?
5. **Build MVP**: Start with validated business model

**Documentation:**
- `docs/SIMULATION-GUIDE.md` — Full simulation guide
- `docs/GAP-MATRIX.md` — Business model validation
- `src/metrics/MONITORING_GUIDE.py` — Monitoring stack guide