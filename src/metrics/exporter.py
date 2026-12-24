"""
Simulation Metrics Exporter

Pushes simulation metrics to InfluxDB for Grafana visualization.
"""

import json
from datetime import datetime
from typing import Dict, List, Any
from influxdb import InfluxDBClient


class SimulationMetricsExporter:
    """Export simulation metrics to InfluxDB."""
    
    def __init__(
        self,
        host: str = "localhost",
        port: int = 8086,
        database: str = "simulation"
    ):
        self.host = host
        self.port = port
        self.database = database
        self.client = InfluxDBClient(
            host=host,
            port=port,
            database=database
        )
        
        # Create database if it doesn't exist
        try:
            self.client.create_database(database)
        except Exception:
            pass  # Database already exists
    
    def export_world_economy_results(self, results: Dict[str, Any]):
        """Export world economy simulation results to InfluxDB."""
        
        points = []
        timestamp = datetime.now().isoformat()
        
        # Extract aggregate metrics
        metrics = results.get("metrics", {})
        
        if metrics:
            # Trade volume
            points.append({
                "measurement": "trade_volume",
                "tags": {"simulation": "world_economy"},
                "time": timestamp,
                "fields": {
                    "value_usd": float(metrics.get("total_value_usd", 0)),
                    "shipment_count": int(metrics.get("total_shipments", 0)),
                    "duty_paid": float(metrics.get("total_duty_paid", 0)),
                    "duty_drawback": float(metrics.get("total_duty_drawback", 0))
                }
            })
            
            # Classification accuracy
            points.append({
                "measurement": "classification_accuracy",
                "tags": {"simulation": "world_economy"},
                "time": timestamp,
                "fields": {
                    "accuracy": float(metrics.get("classification_accuracy", 0)),
                    "audit_rate": float(metrics.get("audit_rate", 0))
                }
            })
            
            # Revenue and costs
            revenue = metrics.get("revenue_usd", 0)
            costs = metrics.get("costs_usd", 0)
            gross_margin = (revenue - costs) / revenue if revenue > 0 else 0
            
            points.append({
                "measurement": "financials",
                "tags": {"simulation": "world_economy"},
                "time": timestamp,
                "fields": {
                    "revenue_usd": float(revenue),
                    "costs_usd": float(costs),
                    "gross_margin": float(gross_margin)
                }
            })
            
            # Additional metrics if available
            if "average_duty_rate" in metrics:
                points.append({
                    "measurement": "duty_calculations",
                    "tags": {"simulation": "world_economy"},
                    "time": timestamp,
                    "fields": {
                        "duty_rate": float(metrics.get("average_duty_rate", 0)),
                        "total_duty": float(metrics.get("total_duty_paid", 0))
                    }
                })
        
        # Write to InfluxDB
        if points:
            self.client.write_points(points)
            print(f"✅ Exported {len(points)} world economy metric points to InfluxDB")
        else:
            print("⚠️  No metric points to export")
    
    def export_fleet_simulation_results(self, results: Dict[str, Any]):
        """Export fleet simulation results to InfluxDB."""
        
        points = []
        timestamp = datetime.now().isoformat()
        
        # Fleet stats
        fleet_stats = results.get("fleet_stats", {})
        if fleet_stats:
            points.append({
                "measurement": "fleet_stats",
                "tags": {"simulation": "fleet"},
                "time": timestamp,
                "fields": {
                    "total_calls": int(fleet_stats.get("total_calls", 0)),
                    "errors": int(fleet_stats.get("errors", 0))
                }
            })
        
        # Classification accuracy
        classifications = results.get("fleet_classifications", [])
        if classifications:
            avg_confidence = sum(c.get("confidence", 0) for c in classifications) / len(classifications)
            points.append({
                "measurement": "fleet_classification",
                "tags": {"simulation": "fleet", "task": "classification"},
                "time": timestamp,
                "fields": {
                    "confidence": float(avg_confidence),
                    "count": int(len(classifications))
                }
            })
        
        # Tariff predictions
        tariff_predictions = results.get("tariff_predictions", [])
        if tariff_predictions:
            avg_probability = sum(p.get("probability", 0) for p in tariff_predictions) / len(tariff_predictions)
            points.append({
                "measurement": "tariff_prediction",
                "tags": {"simulation": "fleet", "task": "prediction"},
                "time": timestamp,
                "fields": {
                    "probability": float(avg_probability),
                    "count": int(len(tariff_predictions))
                }
            })
        
        # Market sentiment
        sentiment = results.get("market_sentiment", {})
        if sentiment:
            points.append({
                "measurement": "market_sentiment",
                "tags": {"simulation": "fleet"},
                "time": timestamp,
                "fields": {
                    "sentiment_score": float(sentiment.get("sentiment_score", 0))
                }
            })
        
        # Write to InfluxDB
        if points:
            self.client.write_points(points)
            print(f"✅ Exported {len(points)} fleet metric points to InfluxDB")
        else:
            print("⚠️  No fleet metric points to export")
    
    def close(self):
        """Close InfluxDB connection."""
        self.client.close()


def export_from_json_file(json_path: str, mode: str = "auto"):
    """Export metrics from a simulation JSON file."""
    
    with open(json_path, "r") as f:
        results = json.load(f)
    
    exporter = SimulationMetricsExporter()
    
    if mode == "auto":
        # Auto-detect based on file contents
        if "fleet_stats" in results.get("results", {}):
            exporter.export_fleet_simulation_results(results["results"])
        else:
            exporter.export_world_economy_results(results["results"])
    elif mode == "fleet":
        exporter.export_fleet_simulation_results(results["results"])
    else:
        exporter.export_world_economy_results(results["results"])
    
    exporter.close()


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Export simulation metrics to InfluxDB")
    parser.add_argument("json_file", help="Path to simulation results JSON file")
    parser.add_argument("--mode", choices=["auto", "fleet", "world"], default="auto",
                       help="Export mode (auto-detect by default)")
    
    args = parser.parse_args()
    
    export_from_json_file(args.json_file, args.mode)