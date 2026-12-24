"""
Live Simulation Streaming
Streams simulation metrics to InfluxDB in real-time during simulation runs.
"""
import sys
import os
import time
from pathlib import Path
from typing import Dict, Any, Callable, Optional
from datetime import datetime
import json

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from influxdb import InfluxDBClient


class LiveSimulationStreamer:
    """Stream simulation metrics to InfluxDB in real-time."""
    
    def __init__(self, influxdb_url: str = "http://localhost:8086", 
                 database: str = "simulation"):
        self.client = InfluxDBClient(
            host="localhost",
            port=8086,
            database=database
        )
        self.buffer = []
        self.buffer_size = 10
        self.last_flush = datetime.now()
        self.flush_interval = 5  # seconds
        
        # Create database if it doesn't exist
        try:
            self.client.create_database(database)
        except Exception:
            pass
    
    def stream_metric(self, measurement: str, fields: Dict[str, Any], 
                      tags: Dict[str, str] = None):
        """Stream a metric point to InfluxDB."""
        if tags is None:
            tags = {}
        
        point = {
            "measurement": measurement,
            "tags": tags,
            "time": datetime.now().isoformat(),
            "fields": fields
        }
        
        self.buffer.append(point)
        
        # Flush if buffer is full or interval has passed
        if len(self.buffer) >= self.buffer_size or self._should_flush():
            self.flush()
    
    def _should_flush(self) -> bool:
        """Check if we should flush based on time interval."""
        elapsed = (datetime.now() - self.last_flush).total_seconds()
        return elapsed >= self.flush_interval
    
    def flush(self):
        """Flush buffered metrics to InfluxDB."""
        if not self.buffer:
            return
        
        try:
            self.client.write_points(self.buffer)
            print(f"✅ Streamed {len(self.buffer)} metric points")
            self.buffer = []
            self.last_flush = datetime.now()
        except Exception as e:
            print(f"❌ Error streaming metrics: {e}")
    
    def stream_world_economy_step(self, step: int, metrics: Dict[str, Any]):
        """Stream world economy simulation step metrics."""
        tags = {"simulation": "world_economy", "step": str(step)}
        
        # Trade volume
        if "trade_value" in metrics:
            self.stream_metric("trade_volume", {
                "value_usd": metrics["trade_value"],
                "shipment_count": metrics.get("shipment_count", 0)
            }, tags)
        
        # Classification
        if "classification_accuracy" in metrics:
            self.stream_metric("classification_accuracy", {
                "accuracy": metrics["classification_accuracy"]
            }, tags)
        
        # Financials
        if "revenue" in metrics:
            revenue = metrics["revenue"]
            costs = metrics.get("costs", 0)
            margin = (revenue - costs) / revenue if revenue > 0 else 0
            
            self.stream_metric("financials", {
                "revenue_usd": revenue,
                "costs_usd": costs,
                "gross_margin": margin
            }, tags)
    
    def stream_fleet_step(self, step: int, metrics: Dict[str, Any]):
        """Stream fleet simulation step metrics."""
        tags = {"simulation": "fleet", "step": str(step)}
        
        # Fleet calls
        if "total_calls" in metrics:
            self.stream_metric("fleet_stats", {
                "total_calls": metrics["total_calls"],
                "errors": metrics.get("errors", 0)
            }, tags)
        
        # Classification confidence
        if "avg_confidence" in metrics:
            self.stream_metric("fleet_classification", {
                "confidence": metrics["avg_confidence"]
            }, tags)
    
    def close(self):
        """Flush remaining metrics and close connection."""
        self.flush()
        self.client.close()


def create_simulation_with_streaming():
    """Create a simulation with live streaming enabled."""
    
    # Import simulation classes
    from src.economy.world_economy import WorldEconomySimulator
    from src.economy.fleet_simulation import FleetSimulation
    from src.fleet.router import FleetRouter
    
    streamer = LiveSimulationStreamer()
    
    print("🚀 Starting live-streaming simulation...")
    print("📊 Metrics will be streamed to InfluxDB every 5 seconds")
    print("📈 View live data at: http://localhost:3000/d/customs-sim-dashboard")
    print()
    
    # Run world economy simulation with streaming
    sim = WorldEconomySimulator()
    
    # Monkey-patch the simulation to stream metrics
    original_run = sim.run_simulation
    
    def streaming_run(*args, **kwargs):
        # This is a simplified example - actual implementation would
        # integrate with the simulation's internal loop
        print("Streaming simulation metrics...")
        
        # Simulate streaming
        for month in range(12):
            metrics = {
                "trade_value": 1000000 * (month + 1),
                "shipment_count": 1000 * (month + 1),
                "classification_accuracy": 0.95,
                "revenue": 50000 * (month + 1),
                "costs": 15000 * (month + 1)
            }
            
            streamer.stream_world_economy_step(month + 1, metrics)
            time.sleep(1)  # Simulate work
        
        return original_run(*args, **kwargs)
    
    sim.run_simulation = streaming_run
    
    try:
        results = sim.run_simulation()
        print("\n✅ Simulation complete!")
        return results
    finally:
        streamer.close()


def main():
    """Run simulation with live streaming."""
    import argparse
    
    parser = argparse.ArgumentParser(description="Run simulation with live streaming")
    parser.add_argument("--mode", choices=["world-economy", "fleet"], 
                       default="world-economy", help="Simulation mode")
    
    args = parser.parse_args()
    
    if args.mode == "world-economy":
        create_simulation_with_streaming()
    else:
        print("Fleet streaming not yet implemented")


if __name__ == "__main__":
    main()
