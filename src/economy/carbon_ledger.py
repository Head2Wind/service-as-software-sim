"""
CarbonLedger Simulation - Automated carbon accounting for SMB supply chains

Models:
- SMB suppliers generating carbon emission data
- AI agents for emissions calculation, data collection, reduction tracking, report generation
- Enterprise customers demanding carbon data from suppliers
- Market dynamics (revenue, retention, reduction progress)

Runs quarterly simulations to track:
- Emissions accuracy (measurement precision)
- Report generation time (efficiency)
- Reduction progress percentage (environmental impact)
- Customer retention rate (business viability)
"""

import random
import json
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
from enum import Enum


class EmissionScope(Enum):
    SCOPE_1 = "scope_1"  # Direct emissions
    SCOPE_2 = "scope_2"  # Purchased electricity
    SCOPE_3 = "scope_3"  # Supply chain emissions


class SupplierIndustry(Enum):
    MANUFACTURING = "manufacturing"
    LOGISTICS = "logistics"
    RETAIL = "retail"
    CONSTRUCTION = "construction"
    FOOD_PROCESSING = "food_processing"


class CustomerTier(Enum):
    SMALL_BUSINESS = "small_business"
    MID_MARKET = "mid_market"
    ENTERPRISE = "enterprise"


@dataclass
class EmissionData:
    """Single carbon emission measurement."""
    id: str
    supplier_id: str
    timestamp: datetime
    scope: EmissionScope
    activity_type: str  # e.g., "electricity", "vehicle_fuel", "refrigerant"
    activity_value: float  # e.g., kWh, liters, kg
    emission_factor: float  # kg CO2e per unit
    total_emissions_kg: float
    confidence_score: float  # 0-1, data quality
    verification_status: str = "pending"  # pending, verified, disputed


@dataclass
class SupplierProfile:
    """SMB supplier using CarbonLedger."""
    id: str
    name: str
    industry: SupplierIndustry
    annual_revenue_usd: float
    employee_count: int
    subscription_tier: str  # per_report, unlimited
    onboarded: bool = False
    monthly_emissions_kg: float = 0.0
    reduction_target_pct: float = 0.0  # Target reduction vs baseline
    reduction_achieved_pct: float = 0.0
    last_report_date: Optional[datetime] = None
    churn_risk: float = 0.0  # 0-1, higher = more likely to churn


@dataclass
class EnterpriseCustomer:
    """Enterprise company demanding carbon data from suppliers."""
    id: str
    name: str
    supplier_ids: List[str]  # Suppliers they require reports from
    compliance_deadline: datetime
    audit_frequency: str  # quarterly, semi_annual, annual
    satisfaction_score: float  # 0-1, based on report quality/timeliness


@dataclass
class Report:
    """Generated carbon accounting report."""
    id: str
    supplier_id: str
    customer_id: str
    period_start: datetime
    period_end: datetime
    generation_time_seconds: float
    total_emissions_kg: float
    scope_breakdown: Dict[str, float]  # scope -> emissions
    reduction_progress_pct: float
    data_quality_score: float  # 0-1, based on confidence scores
    status: str = "draft"  # draft, submitted, approved, rejected


@dataclass
class AIAgentMetrics:
    """Performance metrics for AI agents."""
    emissions_calculation_accuracy: float = 0.0
    data_collection_success_rate: float = 0.0
    reduction_tracking_precision: float = 0.0
    report_generation_speed_avg: float = 0.0  # seconds
    total_reports_generated: int = 0


class CarbonLedgerSimulation:
    """
    Simulates CarbonLedger platform for SMB carbon accounting.
    
    Models:
    - 200 SMB suppliers across 5 industries
    - 50 enterprise customers requiring supplier compliance
    - 4 AI agents (emissions calc, data collection, reduction tracking, reports)
    - Quarterly simulation runs over 2 years
    """
    
    def __init__(self, fleet_router=None):
        self.fleet_router = fleet_router
        
        self.suppliers: List[SupplierProfile] = []
        self.customers: List[EnterpriseCustomer] = []
        self.emissions_data: List[EmissionData] = []
        self.reports: List[Report] = []
        
        self.agent_metrics = AIAgentMetrics()
        
        # Initialize ecosystem
        self._initialize_suppliers()
        self._initialize_enterprise_customers()
    
    def _initialize_suppliers(self):
        """Create realistic SMB supplier profiles."""
        industries = list(SupplierIndustry)
        subscription_plans = ["per_report", "unlimited"]
        
        for i in range(200):
            industry = random.choice(industries)
            revenue = random.uniform(500_000, 50_000_000)
            employees = int(revenue / random.uniform(100_000, 500_000))
            
            # Emissions vary by industry
            base_emissions = {
                SupplierIndustry.MANUFACTURING: 50_000,
                SupplierIndustry.LOGISTICS: 80_000,
                SupplierIndustry.RETAIL: 20_000,
                SupplierIndustry.CONSTRUCTION: 40_000,
                SupplierIndustry.FOOD_PROCESSING: 35_000,
            }[industry]
            
            monthly_emissions = base_emissions * random.uniform(0.7, 1.3)
            
            supplier = SupplierProfile(
                id=f"supplier_{i+1}",
                name=f"Supplier {i+1}",
                industry=industry,
                annual_revenue_usd=revenue,
                employee_count=employees,
                subscription_tier=random.choice(subscription_plans),
                onboarded=random.random() < 0.6,  # 60% onboarded initially
                monthly_emissions_kg=monthly_emissions,
                reduction_target_pct=random.uniform(10, 30),  # 10-30% target
            )
            self.suppliers.append(supplier)
    
    def _initialize_enterprise_customers(self):
        """Create enterprise customers with supplier requirements."""
        for i in range(50):
            # Each enterprise requires reports from 5-20 suppliers
            num_suppliers = random.randint(5, 20)
            supplier_ids = random.sample(
                [s.id for s in self.suppliers],
                k=num_suppliers
            )
            
            customer = EnterpriseCustomer(
                id=f"customer_{i+1}",
                name=f"Enterprise {i+1}",
                supplier_ids=supplier_ids,
                compliance_deadline=datetime(2026, 12, 31) + timedelta(days=random.randint(-90, 90)),
                audit_frequency=random.choice(["quarterly", "semi_annual", "annual"]),
                satisfaction_score=0.7  # Start neutral
            )
            self.customers.append(customer)
    
    def simulate_quarter(self, quarter_num: int, start_date: datetime) -> Dict[str, Any]:
        """
        Simulate one quarter of operation.
        
        Args:
            quarter_num: Quarter number (1-8 for 2 years)
            start_date: Start date of quarter
        
        Returns:
            Quarterly results
        """
        print(f"\n{'='*60}")
        print(f"Quarter {quarter_num} Simulation ({start_date.strftime('%Y-%m-%d')} to {(start_date + timedelta(days=90)).strftime('%Y-%m-%d')})")
        print(f"{'='*60}")
        
        # Phase 1: Data Collection
        collected_data = self._simulate_data_collection()
        
        # Phase 2: Emissions Calculation
        calculated_emissions = self._simulate_emissions_calculation(collected_data)
        
        # Phase 3: Reduction Tracking
        reduction_updates = self._simulate_reduction_tracking(calculated_emissions)
        
        # Phase 4: Report Generation
        generated_reports = self._simulate_report_generation(calculated_emissions, reduction_updates)
        
        # Phase 5: Customer Satisfaction & Retention
        retention_metrics = self._simulate_customer_retention(generated_reports)
        
        # Calculate metrics
        quarter_results = {
            "quarter": quarter_num,
            "start_date": start_date.isoformat(),
            "end_date": (start_date + timedelta(days=90)).isoformat(),
            "data_collection": collected_data,
            "emissions_calculation": calculated_emissions,
            "reduction_tracking": reduction_updates,
            "report_generation": generated_reports,
            "customer_retention": retention_metrics,
            "agent_metrics": asdict(self.agent_metrics),
        }
        
        return quarter_results
    
    def _simulate_data_collection(self) -> Dict[str, Any]:
        """Simulate AI agent collecting emissions data from suppliers."""
        success_count = 0
        data_points = []
        
        for supplier in self.suppliers:
            if not supplier.onboarded:
                continue
            
            # Data collection success rate: 85-95% depending on supplier engagement
            collection_success = random.random() < 0.90
            
            if collection_success:
                # Generate 10-30 data points per supplier per quarter
                num_data_points = random.randint(10, 30)
                
                for _ in range(num_data_points):
                    scope = random.choice(list(EmissionScope))
                    
                    # Activity types by scope
                    activities = {
                        EmissionScope.SCOPE_1: ["natural_gas", "vehicle_fuel", "refrigerant_leak"],
                        EmissionScope.SCOPE_2: ["purchased_electricity", "district_heating"],
                        EmissionScope.SCOPE_3: ["business_travel", "waste_treatment", "purchased_goods"],
                    }[scope]
                    
                    activity_type = random.choice(activities)
                    
                    # Activity value (simplified)
                    activity_value = random.uniform(100, 10_000)
                    
                    # Emission factor (kg CO2e per unit)
                    emission_factors = {
                        "natural_gas": 0.0002,
                        "vehicle_fuel": 0.0025,
                        "refrigerant_leak": 0.003,
                        "purchased_electricity": 0.0005,
                        "district_heating": 0.0003,
                        "business_travel": 0.00015,
                        "waste_treatment": 0.0004,
                        "purchased_goods": 0.0002,
                    }
                    emission_factor = emission_factors[activity_type]
                    
                    total_emissions = activity_value * emission_factor
                    
                    # Confidence score: 0.7-0.99 (data quality)
                    confidence = random.uniform(0.7, 0.99)
                    
                    data_point = EmissionData(
                        id=f"emission_{len(self.emissions_data) + 1}",
                        supplier_id=supplier.id,
                        timestamp=datetime.now() - timedelta(days=random.randint(0, 90)),
                        scope=scope,
                        activity_type=activity_type,
                        activity_value=activity_value,
                        emission_factor=emission_factor,
                        total_emissions_kg=total_emissions,
                        confidence_score=confidence,
                    )
                    
                    data_points.append(data_point)
                    success_count += 1
            
            # Small chance of data quality issues
            if random.random() < 0.05:
                # Flag for manual review
                pass
        
        self.emissions_data.extend(data_points)
        
        # Update agent metrics
        total_suppliers = sum(1 for s in self.suppliers if s.onboarded)
        self.agent_metrics.data_collection_success_rate = (
            success_count / (total_suppliers * 20) if total_suppliers > 0 else 0.0
        )
        
        return {
            "total_data_points": len(data_points),
            "suppliers_collected": sum(1 for s in self.suppliers if s.onboarded),
            "success_rate": self.agent_metrics.data_collection_success_rate,
            "avg_confidence_score": (
                sum(d.confidence_score for d in data_points) / len(data_points) if data_points else 0.0
            ),
        }
    
    def _simulate_emissions_calculation(self, collected_data: Dict[str, Any]) -> Dict[str, Any]:
        """Simulate AI agent calculating emissions accurately."""
        # Accuracy: 92-98% for automated calculations
        accuracy = random.uniform(0.92, 0.98)
        
        # Calculate emissions by supplier
        supplier_emissions = {}
        for data_point in self.emissions_data:
            if data_point.supplier_id not in supplier_emissions:
                supplier_emissions[data_point.supplier_id] = {
                    "total": 0.0,
                    "scope_1": 0.0,
                    "scope_2": 0.0,
                    "scope_3": 0.0,
                }
            
            # Apply accuracy factor (simulates calculation precision)
            adjusted_emissions = data_point.total_emissions_kg * random.uniform(accuracy, 1.0)
            
            supplier_emissions[data_point.supplier_id]["total"] += adjusted_emissions
            supplier_emissions[data_point.supplier_id][data_point.scope.value] += adjusted_emissions
        
        # Update supplier profiles
        for supplier in self.suppliers:
            if supplier.id in supplier_emissions:
                supplier.monthly_emissions_kg = supplier_emissions[supplier.id]["total"] / 3  # Quarterly to monthly
        
        self.agent_metrics.emissions_calculation_accuracy = accuracy
        
        return {
            "accuracy": accuracy,
            "suppliers_calculated": len(supplier_emissions),
            "total_emissions_kg": sum(s["total"] for s in supplier_emissions.values()),
            "scope_distribution": {
                "scope_1": sum(s["scope_1"] for s in supplier_emissions.values()),
                "scope_2": sum(s["scope_2"] for s in supplier_emissions.values()),
                "scope_3": sum(s["scope_3"] for s in supplier_emissions.values()),
            }
        }
    
    def _simulate_reduction_tracking(self, emissions_data: Dict[str, Any]) -> Dict[str, Any]:
        """Simulate AI agent tracking reduction progress."""
        reduction_updates = {}
        precision = random.uniform(0.85, 0.95)
        
        for supplier in self.suppliers:
            if not supplier.onboarded or supplier.monthly_emissions_kg == 0:
                continue
            
            # Baseline emissions (assume first quarter is baseline)
            baseline = supplier.monthly_emissions_kg * random.uniform(0.9, 1.1)
            
            # Reduction achieved (random progress toward target)
            # Some suppliers make faster progress than others
            progress_rate = random.uniform(0.5, 1.5) * precision
            current_reduction = min(
                supplier.reduction_target_pct * progress_rate,
                supplier.reduction_target_pct
            )
            
            supplier.reduction_achieved_pct = current_reduction
            
            reduction_updates[supplier.id] = {
                "baseline_emissions": baseline,
                "current_emissions": supplier.monthly_emissions_kg,
                "reduction_achieved_pct": current_reduction,
                "reduction_target_pct": supplier.reduction_target_pct,
                "on_track": current_reduction >= supplier.reduction_target_pct * 0.8,
            }
        
        self.agent_metrics.reduction_tracking_precision = precision
        
        return {
            "suppliers_tracked": len(reduction_updates),
            "avg_progress": (
                sum(r["reduction_achieved_pct"] for r in reduction_updates.values()) / len(reduction_updates)
                if reduction_updates else 0.0
            ),
            "on_track_count": sum(1 for r in reduction_updates.values() if r["on_track"]),
            "precision": precision,
        }
    
    def _simulate_report_generation(self, emissions_data: Dict[str, Any], reduction_data: Dict[str, Any]) -> Dict[str, Any]:
        """Simulate AI agent generating carbon reports."""
        reports_generated = 0
        generation_times = []
        
        for customer in self.customers:
            for supplier_id in customer.supplier_ids:
                supplier = next((s for s in self.suppliers if s.id == supplier_id), None)
                if not supplier or not supplier.onboarded:
                    continue
                
                # Generation time: 5-30 seconds per report
                gen_time = random.uniform(5, 30)
                
                # Data quality score (based on confidence scores)
                supplier_data = [d for d in self.emissions_data if d.supplier_id == supplier_id]
                data_quality = (
                    sum(d.confidence_score for d in supplier_data) / len(supplier_data)
                    if supplier_data else 0.0
                )
                
                report = Report(
                    id=f"report_{len(self.reports) + 1}",
                    supplier_id=supplier_id,
                    customer_id=customer.id,
                    period_start=datetime.now() - timedelta(days=90),
                    period_end=datetime.now(),
                    generation_time_seconds=gen_time,
                    total_emissions_kg=supplier.monthly_emissions_kg * 3,  # Quarterly
                    scope_breakdown={
                        "scope_1": supplier.monthly_emissions_kg * 0.4,
                        "scope_2": supplier.monthly_emissions_kg * 0.35,
                        "scope_3": supplier.monthly_emissions_kg * 0.25,
                    },
                    reduction_progress_pct=supplier.reduction_achieved_pct,
                    data_quality_score=data_quality,
                    status="submitted",
                )
                
                self.reports.append(report)
                reports_generated += 1
                generation_times.append(gen_time)
        
        self.agent_metrics.report_generation_speed_avg = (
            sum(generation_times) / len(generation_times) if generation_times else 0.0
        )
        self.agent_metrics.total_reports_generated += reports_generated
        
        return {
            "reports_generated": reports_generated,
            "avg_generation_time_seconds": self.agent_metrics.report_generation_speed_avg,
            "total_reports_ever": self.agent_metrics.total_reports_generated,
        }
    
    def _simulate_customer_retention(self, reports_data: Dict[str, Any]) -> Dict[str, Any]:
        """Simulate customer satisfaction and retention."""
        churned_customers = []
        retained_customers = []
        
        for customer in self.customers:
            # Satisfaction based on report quality, timeliness, reduction progress
            satisfaction_factors = []
            
            # Factor 1: Report timeliness (are reports submitted before deadlines?)
            timeliness_score = random.uniform(0.7, 1.0)
            satisfaction_factors.append(timeliness_score)
            
            # Factor 2: Data quality
            data_quality_score = random.uniform(0.75, 0.95)
            satisfaction_factors.append(data_quality_score)
            
            # Factor 3: Supplier reduction progress
            supplier_reduction_avg = (
                sum(s.reduction_achieved_pct for s in self.suppliers if s.id in customer.supplier_ids)
                / len(customer.supplier_ids)
                if customer.supplier_ids else 0.0
            )
            reduction_score = min(supplier_reduction_avg / 30, 1.0)  # Normalize to 30% target
            satisfaction_factors.append(reduction_score)
            
            # Overall satisfaction (weighted average)
            satisfaction = sum(satisfaction_factors) / len(satisfaction_factors)
            customer.satisfaction_score = satisfaction
            
            # Churn probability: inverse of satisfaction
            churn_probability = max(0.0, (1.0 - satisfaction) * 0.3)
            
            if random.random() < churn_probability:
                churned_customers.append(customer.id)
            else:
                retained_customers.append(customer.id)
        
        retention_rate = len(retained_customers) / len(self.customers) if self.customers else 0.0
        
        return {
            "total_customers": len(self.customers),
            "retained": len(retained_customers),
            "churned": len(churned_customers),
            "retention_rate": retention_rate,
            "avg_satisfaction": (
                sum(c.satisfaction_score for c in self.customers) / len(self.customers)
                if self.customers else 0.0
            ),
        }
    
    def calculate_business_metrics(self) -> Dict[str, Any]:
        """Calculate overall business metrics."""
        # Revenue calculation
        per_report_suppliers = sum(1 for s in self.suppliers if s.subscription_tier == "per_report")
        unlimited_suppliers = sum(1 for s in self.suppliers if s.subscription_tier == "unlimited")
        
        # Per-report: $500/quarter
        # Unlimited: $5,000/year = $1,250/quarter
        revenue_per_report = per_report_suppliers * 500
        revenue_unlimited = unlimited_suppliers * 1250
        total_revenue = revenue_per_report + revenue_unlimited
        
        # Costs
        # AI infrastructure: $0.10 per report
        # Data storage: $50 per supplier per quarter
        # Customer support: $100 per enterprise customer per quarter
        ai_cost = self.agent_metrics.total_reports_generated * 0.10
        storage_cost = len(self.suppliers) * 50
        support_cost = len(self.customers) * 100
        total_costs = ai_cost + storage_cost + support_cost
        
        gross_profit = total_revenue - total_costs
        gross_margin = gross_profit / total_revenue if total_revenue > 0 else 0.0
        
        return {
            "total_suppliers": len(self.suppliers),
            "onboarded_suppliers": sum(1 for s in self.suppliers if s.onboarded),
            "total_customers": len(self.customers),
            "revenue": {
                "per_report_revenue": revenue_per_report,
                "unlimited_revenue": revenue_unlimited,
                "total": total_revenue,
            },
            "costs": {
                "ai_infrastructure": ai_cost,
                "data_storage": storage_cost,
                "customer_support": support_cost,
                "total": total_costs,
            },
            "gross_profit": gross_profit,
            "gross_margin": gross_margin,
            "total_emissions_tracked_kg": sum(s.monthly_emissions_kg for s in self.suppliers) * 3,
            "avg_reduction_progress": (
                sum(s.reduction_achieved_pct for s in self.suppliers) / len(self.suppliers)
                if self.suppliers else 0.0
            ),
        }


def run_carbon_ledger_simulation(
    quarters: int = 8,
    fleet_router=None
) -> Dict[str, Any]:
    """
    Run full CarbonLedger simulation over multiple quarters.
    
    Args:
        quarters: Number of quarters to simulate (default: 8 = 2 years)
        fleet_router: LLM fleet router for AI tasks
    
    Returns:
        Complete simulation results
    """
    print(f"\n{'#'*60}")
    print(f"CarbonLedger Simulation - {quarters} Quarters")
    print(f"{'#'*60}")
    
    sim = CarbonLedgerSimulation(fleet_router=fleet_router)
    
    print(f"\nInitialized:")
    print(f"  {len(sim.suppliers)} SMB suppliers")
    print(f"  {len(sim.customers)} enterprise customers")
    
    all_results = []
    start_date = datetime(2025, 1, 1)
    
    for quarter in range(1, quarters + 1):
        quarter_start = start_date + timedelta(days=90 * (quarter - 1))
        quarter_results = sim.simulate_quarter(quarter, quarter_start)
        all_results.append(quarter_results)
    
    # Calculate final business metrics
    business_metrics = sim.calculate_business_metrics()
    
    print(f"\n{'#'*60}")
    print(f"SIMULATION COMPLETE")
    print(f"{'#'*60}\n")
    
    print(f"Business Metrics:")
    print(f"  Total Suppliers: {business_metrics['total_suppliers']}")
    print(f"  Onboarded Suppliers: {business_metrics['onboarded_suppliers']}")
    print(f"  Enterprise Customers: {business_metrics['total_customers']}")
    print(f"  Total Revenue: ${business_metrics['revenue']['total']:,.2f}")
    print(f"  Gross Profit: ${business_metrics['gross_profit']:,.2f}")
    print(f"  Gross Margin: {business_metrics['gross_margin']:.1%}")
    print(f"  Total Emissions Tracked: {business_metrics['total_emissions_tracked_kg']:,.0f} kg CO2e")
    print(f"  Avg Reduction Progress: {business_metrics['avg_reduction_progress']:.1f}%")
    
    print(f"\nAI Agent Performance:")
    print(f"  Emissions Calculation Accuracy: {sim.agent_metrics.emissions_calculation_accuracy:.1%}")
    print(f"  Data Collection Success Rate: {sim.agent_metrics.data_collection_success_rate:.1%}")
    print(f"  Reduction Tracking Precision: {sim.agent_metrics.reduction_tracking_precision:.1%}")
    print(f"  Avg Report Generation Time: {sim.agent_metrics.report_generation_speed_avg:.1f}s")
    print(f"  Total Reports Generated: {sim.agent_metrics.total_reports_generated:,}")
    
    return {
        "simulation_metadata": {
            "name": "CarbonLedger Simulation",
            "timestamp": datetime.now().isoformat(),
            "quarters_simulated": quarters,
            "start_date": start_date.isoformat(),
        },
        "quarterly_results": all_results,
        "business_metrics": business_metrics,
        "agent_metrics": asdict(sim.agent_metrics),
        "final_state": {
            "suppliers": [asdict(s) for s in sim.suppliers],
            "customers": [asdict(c) for c in sim.customers],
            "reports_count": len(sim.reports),
            "emissions_data_points": len(sim.emissions_data),
        }
    }


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Run CarbonLedger simulation")
    parser.add_argument("--quarters", type=int, default=8, help="Number of quarters to simulate")
    parser.add_argument("--output", type=str, default=None, help="Output file path")
    
    args = parser.parse_args()
    
    results = run_carbon_ledger_simulation(quarters=args.quarters)
    
    # Save results
    if args.output:
        output_file = args.output
    else:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = f"simulations/carbon_ledger_{timestamp}.json"
    
    import os
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    with open(output_file, "w") as f:
        json.dump(results, f, indent=2, default=str)
    
    print(f"\n✅ Results saved to {output_file}")