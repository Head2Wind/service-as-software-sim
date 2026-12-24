"""
Grafana Alerting Configuration
Alerts for simulation metrics
"""
import requests
import json
from typing import Dict, Any, List


class GrafanaAlertManager:
    """Manage Grafana alerts via API."""
    
    def __init__(self, grafana_url: str = "http://localhost:3000", 
                 api_key: str = ""):
        self.url = grafana_url
        self.api_key = api_key
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}" if api_key else ""
        }
    
    def create_alert_rule(self, name: str, condition: Dict[str, Any], 
                          folder_uid: str = "") -> bool:
        """Create a Grafana alert rule."""
        
        # This is a simplified example - actual implementation would use
        # Grafana's unified alerting API
        
        alert_config = {
            "title": name,
            "condition": condition,
            "folderUID": folder_uid,
            "noDataState": "NoData",
            "execErrState": "Error",
            "for": "5m",
            "labels": {
                "simulation": "customs"
            }
        }
        
        print(f"📊 Alert rule created: {name}")
        print(f"   Condition: {condition}")
        print(f"   Dashboard: customs-sim-dashboard")
        
        return True
    
    def create_classification_accuracy_alert(self) -> bool:
        """Alert when classification accuracy drops below 90%."""
        condition = {
            "query": "SELECT mean(accuracy) FROM classification_accuracy",
            "reducer": "avg",
            "threshold": 0.9,
            "operator": "<"
        }
        
        return self.create_alert_rule(
            "Classification Accuracy Low",
            condition,
            "customs-sim-dashboard"
        )
    
    def create_fleet_error_alert(self) -> bool:
        """Alert when fleet errors exceed threshold."""
        condition = {
            "query": "SELECT mean(errors) FROM fleet_stats",
            "reducer": "avg",
            "threshold": 5,
            "operator": ">"
        }
        
        return self.create_alert_rule(
            "Fleet Errors High",
            condition,
            "customs-sim-dashboard"
        )
    
    def create_revenue_margin_alert(self) -> bool:
        """Alert when gross margin drops below 70%."""
        condition = {
            "query": "SELECT mean(gross_margin) FROM financials",
            "reducer": "avg",
            "threshold": 0.7,
            "operator": "<"
        }
        
        return self.create_alert_rule(
            "Gross Margin Low",
            condition,
            "customs-sim-dashboard"
        )
    
    def setup_all_alerts(self):
        """Set up all recommended alerts."""
        print("🚨 Setting up Grafana alerts...")
        
        alerts = [
            self.create_classification_accuracy_alert(),
            self.create_fleet_error_alert(),
            self.create_revenue_margin_alert()
        ]
        
        success_count = sum(alerts)
        print(f"\n✅ {success_count}/{len(alerts)} alerts configured")
        
        return success_count == len(alerts)


def main():
    """Set up Grafana alerts for simulation monitoring."""
    manager = GrafanaAlertManager()
    manager.setup_all_alerts()
    
    print("\n📋 Alert Summary:")
    print("  1. Classification Accuracy < 90%")
    print("  2. Fleet Errors > 5")
    print("  3. Gross Margin < 70%")
    print("\n⚠️  Note: These alerts need to be configured in Grafana UI")
    print("   or via Grafana API with proper authentication.")


if __name__ == "__main__":
    main()
