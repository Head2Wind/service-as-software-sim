"""
Tests for ComplianceMesh simulation
"""

import pytest
import random
from datetime import datetime, timedelta
from src.economy.compliance_mesh import (
    ComplianceMeshSimulation,
    run_compliance_mesh_simulation,
    ComplianceFramework,
    CompanyStage,
    ControlStatus,
    AgentTaskType,
)


class TestComplianceMeshSimulation:
    """Test suite for ComplianceMesh simulation."""
    
    def test_initialization(self):
        """Test that simulation initializes correctly."""
        sim = ComplianceMeshSimulation(num_companies=10)
        
        assert len(sim.companies) == 10
        assert len(sim.agents) == 6
        assert len(sim.controls) > 0
        
        # Check agent types
        agent_types = {agent.task_type for agent in sim.agents}
        assert AgentTaskType.EVIDENCE_COLLECTION in agent_types
        assert AgentTaskType.CONTROL_MAPPING in agent_types
        assert AgentTaskType.GAP_DETECTION in agent_types
        assert AgentTaskType.AUDIT_PREP in agent_types
    
    def test_company_profiles(self):
        """Test that company profiles are generated correctly."""
        sim = ComplianceMeshSimulation(num_companies=20)
        
        for company in sim.companies:
            # Check company attributes
            assert company.id.startswith("company_")
            assert company.employee_count >= 10
            assert company.annual_revenue > 0
            assert 0 <= company.compliance_maturity <= 1
            assert company.target_framework in [
                ComplianceFramework.SOC2_TYPE_1,
                ComplianceFramework.SOC2_TYPE_2,
                ComplianceFramework.ISO_27001,
            ]
    
    def test_controls_initialization(self):
        """Test that controls are properly initialized."""
        sim = ComplianceMeshSimulation(num_companies=5)
        
        # Check SOC 2 controls
        soc2_controls = [
            c for c in sim.controls
            if c.framework in [ComplianceFramework.SOC2_TYPE_1, ComplianceFramework.SOC2_TYPE_2]
        ]
        assert len(soc2_controls) == 10  # 10 SOC 2 control definitions
        
        # Check ISO 27001 controls
        iso_controls = [
            c for c in sim.controls
            if c.framework == ComplianceFramework.ISO_27001
        ]
        assert len(iso_controls) == 14  # 14 ISO 27001 control definitions
        
        # Check control attributes
        for control in sim.controls:
            assert control.automation_percentage >= 0
            assert control.automation_percentage <= 1
            assert control.traditional_hours_required > 0
            assert control.audit_hours_required >= 0
    
    def test_certification_process(self):
        """Test that certification process runs successfully."""
        sim = ComplianceMeshSimulation(num_companies=15)
        results = sim.simulate_certification_process()
        
        # Check result structure
        assert "total_companies" in results
        assert "total_controls" in results
        assert "average_automation_percentage" in results
        assert "average_time_to_certification_days" in results
        assert "revenue_usd" in results
        assert "costs_usd" in results
        
        # Check values
        assert results["total_companies"] == 15
        assert results["average_automation_percentage"] > 0
        assert results["average_automation_percentage"] <= 1
        assert results["average_time_to_certification_days"] > 0
        assert results["revenue_usd"] > 0
        assert results["costs_usd"] > 0
    
    def test_time_to_certification(self):
        """Test that automated certification is faster than traditional."""
        sim = ComplianceMeshSimulation(num_companies=30)
        results = sim.simulate_certification_process()
        
        # Automated should be faster
        assert results["average_time_to_certification_days"] < results["traditional_time_to_certification_days"]
        
        # Time reduction should be significant (40-60% reduction)
        time_reduction = (
            1 - results["average_time_to_certification_days"] / 
            results["traditional_time_to_certification_days"]
        )
        assert 0.3 < time_reduction < 0.7
    
    def test_audit_hours_saved(self):
        """Test that audit hours are saved through automation."""
        sim = ComplianceMeshSimulation(num_companies=25)
        results = sim.simulate_certification_process()
        
        # Should save significant hours
        assert results["total_audit_hours_saved"] > 0
        assert results["average_audit_hours_saved"] > 0
        
        # Average hours saved should be reasonable (50-200 hours per company)
        assert 50 < results["average_audit_hours_saved"] < 300
    
    def test_revenue_model(self):
        """Test that revenue model is correct."""
        sim = ComplianceMeshSimulation(num_companies=20)
        results = sim.simulate_certification_process()
        
        # Revenue should be positive
        assert results["revenue_usd"] > 0
        
        # Revenue per company should be in expected range
        revenue_per_company = results["revenue_usd"] / results["total_companies"]
        assert 15_000 <= revenue_per_company <= 30_000
        
        # Costs should be reasonable (20% of revenue)
        cost_ratio = results["costs_usd"] / results["revenue_usd"]
        assert 0.15 < cost_ratio < 0.25
    
    def test_cost_savings_vs_traditional(self):
        """Test cost savings compared to traditional compliance."""
        sim = ComplianceMeshSimulation(num_companies=50)
        results = sim.simulate_certification_process()
        
        # Should save significant costs vs traditional ($50K per certification)
        assert results["cost_savings_vs_traditional"] > 0
        
        # Savings should be substantial (at least 20%)
        traditional_cost = results["total_companies"] * 50_000
        savings_percentage = results["cost_savings_vs_traditional"] / traditional_cost
        assert savings_percentage > 0.20
    
    def test_agent_efficiency(self):
        """Test that AI agents complete tasks efficiently."""
        sim = ComplianceMeshSimulation(num_companies=10)
        results = sim.simulate_certification_process()
        
        # All agents should have completed tasks
        for agent in sim.agents:
            assert agent.tasks_completed > 0
            assert 0 < agent.efficiency <= 1
            assert 0.9 <= agent.accuracy <= 1.0
    
    def test_automation_percentage(self):
        """Test that automation percentages are realistic."""
        sim = ComplianceMeshSimulation(num_companies=5)
        
        # Most controls should have high automation (60-90%)
        automation_values = [c.automation_percentage for c in sim.controls]
        high_automation = sum(1 for a in automation_values if a >= 0.6)
        
        assert high_automation / len(automation_values) > 0.7
    
    def test_simulation_deterministic_with_seed(self):
        """Test that simulation is deterministic with random seed."""
        # Set seed
        random.seed(42)
        sim1 = ComplianceMeshSimulation(num_companies=10)
        results1 = sim1.simulate_certification_process()
        
        # Reset seed
        random.seed(42)
        sim2 = ComplianceMeshSimulation(num_companies=10)
        results2 = sim2.simulate_certification_process()
        
        # Results should be identical
        assert results1["total_companies"] == results2["total_companies"]
        assert results1["total_controls"] == results2["total_controls"]
        assert abs(results1["average_automation_percentage"] - results2["average_automation_percentage"]) < 0.01
    
    def test_company_stage_distribution(self):
        """Test that company stages are distributed realistically."""
        sim = ComplianceMeshSimulation(num_companies=100)
        
        stages = [c.stage for c in sim.companies]
        seed_count = stages.count(CompanyStage.SEED)
        series_a_count = stages.count(CompanyStage.SERIES_A)
        series_b_count = stages.count(CompanyStage.SERIES_B)
        
        # Should have mix of stages (seed should be most common)
        assert seed_count > 0
        assert series_a_count > 0
        assert series_b_count > 0
        
        # Seed should be roughly 40% (with some variance)
        assert 0.2 < seed_count / 100 < 0.6


class TestRunComplianceMeshSimulation:
    """Test the main simulation runner function."""
    
    def test_run_simulation(self):
        """Test that run_compliance_mesh_simulation works."""
        results = run_compliance_mesh_simulation(num_companies=20)
        
        # Check result structure
        assert isinstance(results, dict)
        assert "total_companies" in results
        assert "revenue_usd" in results
        
        # Check values
        assert results["total_companies"] == 20
        assert results["revenue_usd"] > 0
    
    def test_simulation_with_different_company_counts(self):
        """Test simulation with various company counts."""
        for count in [10, 25, 50]:
            results = run_compliance_mesh_simulation(num_companies=count)
            assert results["total_companies"] == count
            assert results["revenue_usd"] > 0


class TestControlFramework:
    """Test control framework definitions."""
    
    def test_soc2_controls_complete(self):
        """Test that SOC 2 controls cover all trust service criteria."""
        from src.economy.compliance_mesh import SOC2_CONTROLS
        
        categories = {c["category"] for c in SOC2_CONTROLS}
        
        # Should cover main TSC categories
        assert "security" in categories
        assert "availability" in categories
        assert "processing_integrity" in categories
    
    def test_iso27001_controls_complete(self):
        """Test that ISO 27001 controls cover main domains."""
        from src.economy.compliance_mesh import ISO_27001_CONTROLS
        
        categories = {c["category"] for c in ISO_27001_CONTROLS}
        
        # Should cover main ISO 27001 domains
        assert "information_security_policies" in categories
        assert "access_control" in categories
        assert "cryptography" in categories
        assert "incident_management" in categories
    
    def test_control_automation_ranges(self):
        """Test that control automation percentages are realistic."""
        from src.economy.compliance_mesh import SOC2_CONTROLS, ISO_27001_CONTROLS
        
        all_controls = SOC2_CONTROLS + ISO_27001_CONTROLS
        
        for control in all_controls:
            # Automation should be between 0.5 and 0.95
            assert 0.5 <= control["automation_percentage"] <= 0.95
            
            # Traditional hours should be reasonable (20-60 hours)
            assert 20 <= control["traditional_hours"] <= 60


class TestBusinessModel:
    """Test business model assumptions."""
    
    def test_pricing_model(self):
        """Test that pricing is within target range."""
        sim = ComplianceMeshSimulation(num_companies=100)
        results = sim.simulate_certification_process()
        
        # Revenue per company should be $15K-$30K
        avg_revenue = results["revenue_usd"] / results["total_companies"]
        assert 15_000 <= avg_revenue <= 30_000
    
    def test_cost_structure(self):
        """Test that cost structure supports profitability."""
        sim = ComplianceMeshSimulation(num_companies=50)
        results = sim.simulate_certification_process()
        
        # Gross margin should be healthy (>70%)
        gross_margin = (
            (results["revenue_usd"] - results["costs_usd"]) / 
            results["revenue_usd"]
        )
        assert gross_margin > 0.70
    
    def test_market_savings(self):
        """Test that market savings vs traditional are significant."""
        sim = ComplianceMeshSimulation(num_companies=100)
        results = sim.simulate_certification_process()
        
        # Should save at least $20K per company vs traditional
        traditional_cost = results["total_companies"] * 50_000
        savings_per_company = results["cost_savings_vs_traditional"] / results["total_companies"]
        assert savings_per_company >= 20_000
    
    def test_monitoring_revenue_model(self):
        """Test that $2K/month monitoring adds to lifetime value."""
        # This test validates the business model assumption
        # that continuous monitoring adds recurring revenue
        
        certification_revenue = 25_000  # Average certification
        monthly_monitoring = 2_000
        monitoring_months = 12  # First year
        
        first_year_ltv = certification_revenue + (monthly_monitoring * monitoring_months)
        
        # LTV should be significantly higher than one-time certification
        assert first_year_ltv > certification_revenue * 1.5


if __name__ == "__main__":
    pytest.main([__file__, "-v"])