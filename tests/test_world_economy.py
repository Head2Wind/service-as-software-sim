"""
Tests for Virtual World Economy Simulation

Tests:
- Trade flow generation
- Customs processing
- Tariff event simulation
- Metrics calculation
- Fleet integration
"""

import pytest
import sys
from datetime import datetime
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.economy.world_economy import (
    VirtualWorldEconomy,
    TradeFlow,
    TariffEvent,
    ImporterProfile,
    SimulationMetrics,
    TradeFlowDirection,
    TariffEventType,
    ProductCategory,
    run_world_economy_simulation
)


class TestVirtualWorldEconomy:
    """Test suite for VirtualWorldEconomy."""
    
    def test_initialization(self):
        """Test economy initialization."""
        sim = VirtualWorldEconomy()
        
        assert len(sim.importers) == 50
        assert len(sim.trade_flows) == 0
        assert len(sim.tariff_events) == 0
        assert len(sim.HISTORICAL_EVENTS) == 3
    
    def test_importer_profiles(self):
        """Test importer profile generation."""
        sim = VirtualWorldEconomy()
        
        for importer in sim.importers:
            assert importer.annual_revenue_usd >= 10_000_000
            assert importer.annual_revenue_usd <= 500_000_000
            assert importer.sku_count >= 1000
            assert importer.sku_count <= 10000
            assert 0.6 <= importer.compliance_score <= 0.95
            assert len(importer.origin_countries) >= 2
    
    def test_trade_flow_generation(self):
        """Test trade flow generation."""
        sim = VirtualWorldEconomy()
        
        # Generate a single trade flow
        importer = sim.importers[0]
        flow = sim._generate_trade_flow(importer, datetime(2026, 1, 1))
        
        assert flow.id.startswith("flow_")
        assert flow.direction == TradeFlowDirection.IMPORT
        assert flow.destination_country == "US"
        assert flow.value_usd > 0
        assert flow.weight_kg > 0
        assert flow.hts_code is not None
    
    def test_customs_processing(self):
        """Test customs entry processing."""
        sim = VirtualWorldEconomy()
        
        # Generate a trade flow
        importer = sim.importers[0]
        flow = sim._generate_trade_flow(importer, datetime(2026, 1, 1))
        
        # Process it
        sim._process_customs_entry(flow)
        
        assert flow.status == "cleared"
        assert flow.classification_code is not None
        assert flow.classification_confidence is not None
        assert flow.duty_rate is not None
        assert flow.duty_amount is not None
        assert 0.0 <= flow.classification_confidence <= 1.0
    
    def test_duty_rate_calculation(self):
        """Test duty rate calculation."""
        sim = VirtualWorldEconomy()
        
        # Test electronics (duty-free)
        rate = sim._get_duty_rate("8517.62.00", "CN")
        assert rate == 0.0
        
        # Test machinery (2.5%)
        rate = sim._get_duty_rate("8482.10.50", "DE")
        assert rate == 0.025
        
        # Test textiles (14%)
        rate = sim._get_duty_rate("6203.42.40", "CN")
        assert rate == 0.14
    
    def test_tariff_events(self):
        """Test tariff event simulation."""
        sim = VirtualWorldEconomy()
        
        # Simulate tariff events
        sim._simulate_tariff_events()
        
        # Events should be generated based on probability
        # (This is probabilistic, so we just check the structure)
        for event in sim.tariff_events:
            assert event.id.startswith("tariff_")
            assert event.event_type in TariffEventType
            assert len(event.affected_hts_codes) > 0
            assert len(event.affected_countries) > 0
            assert 0.0 <= event.prediction_confidence <= 1.0
    
    def test_metrics_calculation(self):
        """Test metrics calculation."""
        sim = VirtualWorldEconomy()
        
        # Generate some trade flows
        for i in range(10):
            importer = sim.importers[i % len(sim.importers)]
            flow = sim._generate_trade_flow(importer, datetime(2026, 1, 1))
            sim._process_customs_entry(flow)
            sim.trade_flows.append(flow)
        
        # Calculate metrics
        sim._calculate_metrics()
        
        assert sim.metrics.total_shipments == 10
        assert sim.metrics.total_value_usd > 0
        assert sim.metrics.total_duty_paid > 0
        assert 0.0 <= sim.metrics.classification_accuracy <= 1.0
        assert 0.0 <= sim.metrics.audit_rate <= 1.0
        assert sim.metrics.revenue_usd > 0
        assert sim.metrics.costs_usd > 0
    
    def test_full_simulation(self):
        """Test full simulation run."""
        results = run_world_economy_simulation(months=1)
        
        assert results["total_flows"] > 0
        assert "metrics" in results
        
        metrics = results["metrics"]
        assert metrics["total_shipments"] > 0
        assert metrics["total_value_usd"] > 0
        assert metrics["classification_accuracy"] > 0.90  # Should be ~95%
        assert metrics["revenue_usd"] > 0
        assert metrics["costs_usd"] > 0
        
        # Verify unit economics
        gross_profit = metrics["revenue_usd"] - metrics["costs_usd"]
        gross_margin = gross_profit / metrics["revenue_usd"]
        
        assert gross_margin > 0.50  # Should be >50% margin


class TestSimulationMetrics:
    """Test SimulationMetrics dataclass."""
    
    def test_gross_profit_property(self):
        """Test gross profit calculation."""
        metrics = SimulationMetrics()
        metrics.revenue_usd = 1000
        metrics.costs_usd = 600
        
        assert metrics.gross_profit == 400
    
    def test_gross_margin_property(self):
        """Test gross margin calculation."""
        metrics = SimulationMetrics()
        metrics.revenue_usd = 1000
        metrics.costs_usd = 600
        
        assert metrics.gross_margin == 0.40
        
        # Test edge case (zero revenue)
        metrics_zero = SimulationMetrics()
        metrics_zero.revenue_usd = 0
        metrics_zero.costs_usd = 600
        
        assert metrics_zero.gross_margin == 0.0


class TestTradeFlow:
    """Test TradeFlow dataclass."""
    
    def test_trade_flow_creation(self):
        """Test trade flow creation."""
        flow = TradeFlow(
            id="test_flow",
            timestamp=datetime(2026, 1, 1),
            direction=TradeFlowDirection.IMPORT,
            origin_country="CN",
            destination_country="US",
            product_category=ProductCategory.ELECTRONICS,
            hts_code="8517.62.00",
            value_usd=100000,
            weight_kg=500,
            importer_id="importer_1"
        )
        
        assert flow.id == "test_flow"
        assert flow.direction == TradeFlowDirection.IMPORT
        assert flow.status == "pending"
        assert flow.classification_code is None


class TestTariffEvent:
    """Test TariffEvent dataclass."""
    
    def test_tariff_event_creation(self):
        """Test tariff event creation."""
        event = TariffEvent(
            id="test_event",
            timestamp=datetime(2026, 1, 1),
            event_type=TariffEventType.SECTION_301,
            affected_hts_codes=["8517.62.00"],
            affected_countries=["CN"],
            old_rate=0.0,
            new_rate=0.25,
            effective_date=datetime(2026, 2, 1),
            description="Section 301 tariff increase"
        )
        
        assert event.id == "test_event"
        assert event.event_type == TariffEventType.SECTION_301
        assert len(event.affected_hts_codes) == 1
        assert event.prediction_confidence == 0.0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])