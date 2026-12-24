"""
Complete Monitoring Setup
Sets up Grafana dashboard, alerts, and live streaming for simulation monitoring.
"""
import sys
import os
import json
import subprocess
from pathlib import Path
from datetime import datetime

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))


def check_dependencies():
    """Check if all required dependencies are installed."""
    print("🔍 Checking dependencies...")
    
    required = [
        "influxdb",
        "requests"
    ]
    
    missing = []
    for package in required:
        try:
            __import__(package)
            print(f"  ✅ {package}")
        except ImportError:
            print(f"  ❌ {package} - NOT INSTALLED")
            missing.append(package)
    
    if missing:
        print(f"\n⚠️  Missing packages: {', '.join(missing)}")
        print(f"   Install with: pip install {' '.join(missing)}")
        return False
    
    print("✅ All dependencies installed")
    return True


def check_influxdb():
    """Check if InfluxDB is running."""
    print("\n🔍 Checking InfluxDB...")
    
    import requests
    
    try:
        response = requests.get("http://localhost:8086/health", timeout=2)
        if response.status_code == 200:
            print("  ✅ InfluxDB is running")
            return True
        else:
            print(f"  ❌ InfluxDB returned status {response.status_code}")
            return False
    except Exception as e:
        print(f"  ❌ Cannot connect to InfluxDB: {e}")
        return False


def check_grafana():
    """Check if Grafana is running."""
    print("\n🔍 Checking Grafana...")
    
    import requests
    
    try:
        response = requests.get("http://localhost:3000/api/health", timeout=2)
        if response.status_code == 200:
            data = response.json()
            print(f"  ✅ Grafana is running (version {data.get('version', 'unknown')})")
            return True
        else:
            print(f"  ❌ Grafana returned status {response.status_code}")
            return False
    except Exception as e:
        print(f"  ❌ Cannot connect to Grafana: {e}")
        return False


def create_influxdb_database():
    """Create the simulation database in InfluxDB."""
    print("\n🔍 Creating InfluxDB database...")
    
    import requests
    
    try:
        response = requests.post(
            "http://localhost:8086/query",
            data={"q": "CREATE DATABASE simulation"},
            timeout=5
        )
        if response.status_code == 200:
            print("  ✅ Database 'simulation' created/verified")
            return True
        else:
            print(f"  ❌ Failed to create database: {response.status_code}")
            return False
    except Exception as e:
        print(f"  ❌ Error: {e}")
        return False


def setup_grafana_datasource():
    """Set up Grafana data source for simulation database."""
    print("\n🔍 Setting up Grafana data source...")
    
    # Check if data source file exists
    datasource_file = Path("B:/repos/home-automation/grafana/provisioning/datasources/simulation.yaml")
    
    if datasource_file.exists():
        print(f"  ✅ Data source file exists: {datasource_file}")
        return True
    else:
        print(f"  ❌ Data source file missing: {datasource_file}")
        return False


def setup_grafana_dashboard():
    """Set up Grafana dashboard."""
    print("\n🔍 Setting up Grafana dashboard...")
    
    dashboard_file = Path("B:/repos/home-automation/grafana/provisioning/dashboards/json/simulation.json")
    
    if dashboard_file.exists():
        print(f"  ✅ Dashboard file exists: {dashboard_file}")
        return True
    else:
        print(f"  ❌ Dashboard file missing: {dashboard_file}")
        return False


def export_sample_data():
    """Export sample data to verify the pipeline works."""
    print("\n🔍 Testing data export pipeline...")
    
    from src.metrics.exporter import SimulationMetricsExporter
    
    # Create sample data
    sample_results = {
        "metrics": {
            "total_value_usd": 1000000,
            "total_shipments": 1000,
            "total_duty_paid": 50000,
            "total_duty_drawback": 10000,
            "classification_accuracy": 0.95,
            "audit_rate": 0.05,
            "revenue_usd": 100000,
            "costs_usd": 30000,
            "average_duty_rate": 0.05
        }
    }
    
    exporter = SimulationMetricsExporter()
    exporter.export_world_economy_results(sample_results)
    exporter.close()
    
    print("  ✅ Sample data exported")
    return True


def main():
    """Run complete monitoring setup."""
    print("=" * 60)
    print("Simulation Monitoring Setup")
    print("=" * 60)
    print()
    
    # Check dependencies
    if not check_dependencies():
        print("\n❌ Setup failed: missing dependencies")
        return 1
    
    # Check services
    if not check_influxdb():
        print("\n❌ Setup failed: InfluxDB not running")
        return 1
    
    if not check_grafana():
        print("\n❌ Setup failed: Grafana not running")
        return 1
    
    # Set up database
    if not create_influxdb_database():
        print("\n❌ Setup failed: cannot create database")
        return 1
    
    # Check Grafana configuration
    if not setup_grafana_datasource():
        print("\n⚠️  Warning: Grafana data source not configured")
    
    if not setup_grafana_dashboard():
        print("\n⚠️  Warning: Grafana dashboard not configured")
    
    # Test data pipeline
    if not export_sample_data():
        print("\n❌ Setup failed: cannot export data")
        return 1
    
    print("\n" + "=" * 60)
    print("✅ Monitoring setup complete!")
    print("=" * 60)
    print()
    print("📊 Dashboard: http://localhost:3000/d/customs-sim-dashboard")
    print("📈 InfluxDB: http://localhost:8086")
    print()
    print("Next steps:")
    print("  1. Run a simulation to generate data")
    print("  2. Export metrics: python src/metrics/exporter.py <file.json> --mode fleet")
    print("  3. View dashboard in browser")
    print("  4. Set up alerts in Grafana UI")
    print()
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
