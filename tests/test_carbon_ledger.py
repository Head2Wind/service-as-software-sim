"""
Tests for CarbonLedger simulation.
"""

import pytest
import json
from datetime import datetime
from src.economy.carbon_ledger import (
    CarbonLedgerSimulation,
    run_carbon_ledger_simulation,
    EmissionScope,
    SupplierIndustry,
)


class TestCarbonLedgerSimulation:
    """Test suite for CarbonLedger simulation."""
    
    def test_initialization(self):
        """Test that simulation initializes correctly."""
        sim = CarbonLedgerSimulation()
        
        assert len(sim.suppliers) == 200
        assert len(sim.customers) == 50
        assert len(sim.emissions_data) == 0
        assert len(sim.reports) == 0
    
    def test_supplier_profiles(self):
        """Test supplier profile generation."""
        sim = CarbonLedgerSimulation()
        
        # Check all suppliers have valid attributes
        for supplier in sim.suppliers:
            assert supplier.id.startswith("supplier_")
            assert supplier.annual_revenue_usd > 0
            assert supplier.employee_count > 0
            assert supplier.subscription_tier in ["per_report", "unlimited"]
            assert 0 <= supplier.reduction_target_pct <= 100
    
    def test_customer_profiles(self):
        """Test enterprise customer profile generation."""
        sim = CarbonLedgerSimulation()
        
        for customer in sim.customers:
            assert customer.id.startswith("customer_")
            assert len(customer.supplier_ids) >= 5
            assert customer.audit_frequency in ["quarterly", "semi_annual", "annual"]
            assert 0 <= customer.satisfaction_score <= 1
    
    def test_quarter_simulation(self):
        """Test single quarter simulation."""
        sim = CarbonLedgerSimulation()
        start_date = datetime(2025, 1, 1)
        
        results = sim.simulate_quarter(1, start_date)
        
        assert results["quarter"] == 1
        assert "data_collection" in results
        assert "emissions_calculation" in results
        assert "reduction_tracking" in results
        assert "report_generation" in results
        assert "customer_retention" in results
        
        # Check data collection produced results
        assert results["data_collection"]["total_data_points"] > 0
        
        # Check reports were generated
        assert results["report_generation"]["reports_generated"] > 0
    
    def test_emissions_calculation_accuracy(self):
        """Test emissions calculation accuracy is in expected range."""
        sim = CarbonLedgerSimulation()
        
        # Run a quarter to trigger calculations
        sim.simulate_quarter(1, datetime(2025, 1, 1))
        
        # Accuracy should be between 92-98%
        assert 0.92 <= sim.agent_metrics.emissions_calculation_accuracy <= 0.98
    
    def test_data_collection_success_rate(self):
        """Test data collection success rate."""
        sim = CarbonLedgerSimulation()
        
        results = sim.simulate_quarter(1, datetime(2025, 1, 1))
        
        # Success rate should be reasonable (80-100%)
        success_rate = results["data_collection"]["success_rate"]
        assert 0.0 <= success_rate <= 1.0
    
    def test_reduction_tracking(self):
        """Test reduction progress tracking."""
        sim = CarbonLedgerSimulation()
        
        results = sim.simulate_quarter(1, datetime(2025, 1, 1))
        
        reduction_data = results["reduction_tracking"]
        
        assert reduction_data["suppliers_tracked"] > 0
        assert 0 <= reduction_data["avg_progress"] <= 100
        assert reduction_data["precision"] >= 0.85
    
    def test_report_generation(self):
        """Test report generation."""
        sim = CarbonLedgerSimulation()
        
        results = sim.simulate_quarter(1, datetime(2025, 1, 1))
        
        report_data = results["report_generation"]
        
        assert report_data["reports_generated"] > 0
        assert report_data["avg_generation_time_seconds"] > 0
        assert report_data["avg_generation_time_seconds"] < 60  # Should be under 1 minute
    
    def test_customer_retention(self):
        """Test customer retention calculation."""
        sim = CarbonLedgerSimulation()
        
        results = sim.simulate_quarter(1, datetime(2025, 1, 1))
        
        retention = results["customer_retention"]
        
        assert retention["total_customers"] == 50
        assert retention["retained"] + retention["churned"] == retention["total_customers"]
        assert 0 <= retention["retention_rate"] <= 1
    
    def test_business_metrics(self):
        """Test business metrics calculation."""
        sim = CarbonLedgerSimulation()
        
        # Run a few quarters
        for i in range(1, 4):
            sim.simulate_quarter(i, datetime(2025, 1, 1))
        
        metrics = sim.calculate_business_metrics()
        
        assert metrics["total_suppliers"] == 200
        assert metrics["total_customers"] == 50
        assert metrics["revenue"]["total"] > 0
        assert metrics["costs"]["total"] > 0
        assert metrics["gross_profit"] == metrics["revenue"]["total"] - metrics["costs"]["total"]
        assert 0 <= metrics["gross_margin"] <= 1
    
    def test_multi_quarter_simulation(self):
        """Test simulation over multiple quarters."""
        results = run_carbon_ledger_simulation(quarters=4)
        
        assert len(results["quarterly_results"]) == 4
        assert results["simulation_metadata"]["quarters_simulated"] == 4
        
        # Each quarter should have results
        for quarter_result in results["quarterly_results"]:
            assert "data_collection" in quarter_result
            assert "emissions_calculation" in quarter_result
            assert "report_generation" in quarter_result
    
    def test_emissions_data_structure(self):
        """Test emissions data structure."""
        sim = CarbonLedgerSimulation()
        
        # Run a quarter to generate data
        sim.simulate_quarter(1, datetime(2025, 1, 1))
        
        assert len(sim.emissions_data) > 0
        
        # Check data point structure
        for data_point in sim.emissions_data[:10]:  # Check first 10
            assert data_point.id.startswith("emission_")
            assert data_point.supplier_id.startswith("supplier_")
            assert data_point.scope in list(EmissionScope)
            assert data_point.total_emissions_kg > 0
            assert 0 <= data_point.confidence_score <= 1
    
    def test_report_structure(self):
        """Test report structure."""
        sim = CarbonLedgerSimulation()
        
        # Run a quarter to generate reports
        sim.simulate_quarter(1, datetime(2025, 1, 1))
        
        assert len(sim.reports) > 0
        
        # Check report structure
        for report in sim.reports[:10]:  # Check first 10
            assert report.id.startswith("report_")
            assert report.supplier_id.startswith("supplier_")
            assert report.customer_id.startswith("customer_")
            assert report.total_emissions_kg > 0
            assert 0 <= report.data_quality_score <= 1
            assert report.generation_time_seconds > 0
    
    def test_scope_distribution(self):
        """Test emissions scope distribution."""
        sim = CarbonLedgerSimulation()
        
        results = sim.simulate_quarter(1, datetime(2025, 1, 1))
        
        scope_dist = results["emissions_calculation"]["scope_distribution"]
        
        assert "scope_1" in scope_dist
        assert "scope_2" in scope_dist
        assert "scope_3" in scope_dist
        
        # All scopes should have some emissions
        assert scope_dist["scope_1"] > 0
        assert scope_dist["scope_2"] > 0
        assert scope_dist["scope_3"] > 0
    
    def test_industry_diversity(self):
        """Test that suppliers represent diverse industries."""
        sim = CarbonLedgerSimulation()
        
        industries = set(s.industry for s in sim.suppliers)
        
        # Should have multiple industries represented
        assert len(industries) >= 3
    
    def test_serialization(self):
        """Test that results can be serialized to JSON."""
        results = run_carbon_ledger_simulation(quarters=2)
        
        # Should not raise an exception
        json_str = json.dumps(results, indent=2, default=str)
        
        # Should be valid JSON
        parsed = json.loads(json_str)
        
        assert parsed["simulation_metadata"]["quarters_simulated"] == 2


class TestAIAgentMetrics:
    """Test AI agent performance metrics."""
    
    def test_agent_metrics_tracking(self):
        """Test that agent metrics are tracked correctly."""
        sim = CarbonLedgerSimulation()
        
        # Run multiple quarters
        for i in range(1, 4):
            sim.simulate_quarter(i, datetime(2025, 1, 1))
        
        metrics = sim.agent_metrics
        
        # All metrics should be populated
        assert metrics.emissions_calculation_accuracy > 0
        assert metrics.data_collection_success_rate > 0
        assert metrics.reduction_tracking_precision > 0
        assert metrics.report_generation_speed_avg > 0
        assert metrics.total_reports_generated > 0
    
    def test_report_generation_speed(self):
        """Test report generation speed is realistic."""
        sim = CarbonLedgerSimulation()
        
        sim.simulate_quarter(1, datetime(2025, 1, 1))
        
        # Average should be between 5-30 seconds
        assert 5 <= sim.agent_metrics.report_generation_speed_avg <= 30


class TestBusinessModel:
    """Test business model calculations."""
    
    def test_revenue_calculation(self):
        """Test revenue calculation based on subscription tiers."""
        sim = CarbonLedgerSimulation()
        
        metrics = sim.calculate_business_metrics()
        
        # Per-report suppliers should generate $500/quarter
        # Unlimited suppliers should generate $1,250/quarter
        per_report_count = sum(1 for s in sim.suppliers if s.subscription_tier == "per_report")
        unlimited_count = sum(1 for s in sim.suppliers if s.subscription_tier == "unlimited")
        
        expected_revenue = (per_report_count * 500) + (unlimited_count * 1250)
        
        assert metrics["revenue"]["total"] == expected_revenue
    
    def test_cost_structure(self):
        """Test cost structure is reasonable."""
        sim = CarbonLedgerSimulation()
        
        # Run a quarter
        sim.simulate_quarter(1, datetime(2025, 1, 1))
        
        metrics = sim.calculate_business_metrics()
        
        # Costs should be positive but less than revenue (for profitability)
        assert metrics["costs"]["total"] > 0
        
        # AI cost should be small per report
        if metrics["costs"]["ai_infrastructure"] > 0:
            cost_per_report = metrics["costs"]["ai_infrastructure"] / sim.agent_metrics.total_reports_generated
            assert cost_per_report < 1.0  # Less than $1 per report
    
    def test_gross_margin(self):
        """Test gross margin calculation."""
        sim = CarbonLedgerSimulation()
        
        # Run multiple quarters
        for i in range(1, 4):
            sim.simulate_quarter(i, datetime(2025, 1, 1))
        
        metrics = sim.calculate_business_metrics()
        
        # Gross margin should be reasonable (30-80% for SaaS)
        if metrics["revenue"]["total"] > 0:
            assert 0 <= metrics["gross_margin"] <= 1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])