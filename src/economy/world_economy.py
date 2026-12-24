"""
Virtual World Economy Simulation for Customs-as-a-Service

Models a realistic global trade economy with:
- Historical trade patterns (2020-2026)
- Tariff volatility events (Section 301, 232, IEEPA)
- Importer behavior (volume, product mix, compliance)
- Customs processing (classification, duty calculation, audits)
- Market dynamics (trade wars, FTAs, supply chain shifts)

Runs on LLM fleet for:
- Tariff change prediction (chance-o-meter)
- Classification accuracy simulation
- News sentiment analysis
- Market trend detection
"""

import random
import json
import statistics
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
from enum import Enum


class TradeFlowDirection(Enum):
    IMPORT = "import"
    EXPORT = "export"


class TariffEventType(Enum):
    SECTION_301 = "section_301"  # China tariffs
    SECTION_232 = "section_232"  # National security (steel, aluminum)
    IEEPA = "ieepa"  # Emergency powers
    FTA = "fta"  # Free trade agreement
    ANTI_DUMPING = "anti_dumping"
    COUNTVAILING = "countervailing"


class ProductCategory(Enum):
    ELECTRONICS = "electronics"
    MACHINERY = "machinery"
    TEXTILES = "textiles"
    AUTOMOTIVE = "automotive"
    CHEMICALS = "chemicals"
    FOOD_AGRICULTURE = "food_agriculture"
    PHARMACEUTICALS = "pharmaceuticals"
    CONSUMER_GOODS = "consumer_goods"
    INDUSTRIAL_SUPPLIES = "industrial_supplies"


@dataclass
class TradeFlow:
    """Represents a single trade flow (shipment)."""
    id: str
    timestamp: datetime
    direction: TradeFlowDirection
    origin_country: str
    destination_country: str
    product_category: ProductCategory
    hts_code: str
    value_usd: float
    weight_kg: float
    importer_id: str
    status: str = "pending"
    
    # Customs processing
    classification_code: Optional[str] = None
    classification_confidence: Optional[float] = None
    duty_rate: Optional[float] = None
    duty_amount: Optional[float] = None
    classification_error: bool = False
    audit_flag: bool = False


@dataclass
class TariffEvent:
    """Represents a tariff change event."""
    id: str
    timestamp: datetime
    event_type: TariffEventType
    affected_hts_codes: List[str]
    affected_countries: List[str]
    old_rate: float
    new_rate: float
    effective_date: datetime
    description: str
    prediction_confidence: float = 0.0


@dataclass
class ImporterProfile:
    """Represents a customer (importer) profile."""
    id: str
    name: str
    annual_revenue_usd: float
    sku_count: int
    product_mix: Dict[ProductCategory, float]  # Category -> percentage
    compliance_score: float  # 0-1, higher is better
    monthly_shipments: int
    avg_shipment_value: float
    origin_countries: List[str]


@dataclass
class SimulationMetrics:
    """Simulation performance metrics."""
    total_shipments: int = 0
    total_value_usd: float = 0.0
    total_duty_paid: float = 0.0
    total_duty_drawback: float = 0.0
    classification_accuracy: float = 0.0
    audit_rate: float = 0.0
    tariff_events_triggered: int = 0
    revenue_usd: float = 0.0
    costs_usd: float = 0.0
    
    @property
    def gross_profit(self) -> float:
        return self.revenue_usd - self.costs_usd
    
    @property
    def gross_margin(self) -> float:
        if self.revenue_usd == 0:
            return 0.0
        return self.gross_profit / self.revenue_usd


class VirtualWorldEconomy:
    """
    Simulates a virtual world economy for customs brokerage testing.
    
    Historical patterns modeled:
    - 2020-2021: Pandemic supply chain disruption
    - 2022-2023: Inflation, shipping cost spikes
    - 2024-2026: Tariff volatility, trade realignment
    """
    
    # Historical tariff volatility events (simplified from real data)
    HISTORICAL_EVENTS = [
        {
            "event_type": TariffEventType.SECTION_301,
            "year": 2024,
            "affected_hts_codes": ["8517.62.00", "8471.30.01", "8542.31.00"],
            "affected_countries": ["CN"],
            "rate_change": 0.25,  # 25% increase
            "probability": 0.3
        },
        {
            "event_type": TariffEventType.SECTION_232,
            "year": 2025,
            "affected_hts_codes": ["7208.39.00", "7606.12.30"],
            "affected_countries": ["EU", "JP", "KR"],
            "rate_change": 0.10,  # 10% increase
            "probability": 0.2
        },
        {
            "event_type": TariffEventType.FTA,
            "year": 2025,
            "affected_hts_codes": ["*"],  # All codes
            "affected_countries": ["MX", "CA"],
            "rate_change": -0.05,  # 5% decrease
            "probability": 0.4
        },
    ]
    
    def __init__(self, fleet_router=None, chance_o_meter=None):
        self.fleet_router = fleet_router
        self.chance_o_meter = chance_o_meter
        
        self.trade_flows: List[TradeFlow] = []
        self.tariff_events: List[TariffEvent] = []
        self.importers: List[ImporterProfile] = []
        self.metrics = SimulationMetrics()
        
        # Initialize economy
        self._initialize_importers()
        self._initialize_trade_patterns()
    
    def _initialize_importers(self):
        """Create a realistic mix of importers."""
        # Mid-market importers (our target)
        for i in range(50):
            revenue = random.uniform(10_000_000, 500_000_000)
            sku_count = random.randint(1000, 10000)
            
            # Product mix (realistic distribution)
            product_mix = {
                ProductCategory.ELECTRONICS: random.uniform(0.1, 0.4),
                ProductCategory.MACHINERY: random.uniform(0.05, 0.25),
                ProductCategory.CONSUMER_GOODS: random.uniform(0.1, 0.3),
                ProductCategory.INDUSTRIAL_SUPPLIES: random.uniform(0.05, 0.2),
            }
            
            # Normalize to 1.0
            total = sum(product_mix.values())
            product_mix = {k: v/total for k, v in product_mix.items()}
            
            importer = ImporterProfile(
                id=f"importer_{i+1}",
                name=f"Importer {i+1}",
                annual_revenue_usd=revenue,
                sku_count=sku_count,
                product_mix=product_mix,
                compliance_score=random.uniform(0.6, 0.95),
                monthly_shipments=random.randint(5, 100),
                avg_shipment_value=random.uniform(50_000, 2_000_000),
                origin_countries=random.sample(
                    ["CN", "MX", "DE", "JP", "KR", "TW", "IT", "GB"],
                    k=random.randint(2, 5)
                )
            )
            self.importers.append(importer)
    
    def _initialize_trade_patterns(self):
        """Initialize historical trade flow patterns."""
        # Monthly seasonality (Q4 peak, Q1 slow)
        self.seasonality_factors = {
            1: 0.7, 2: 0.75, 3: 0.85,
            4: 0.9, 5: 0.95, 6: 1.0,
            7: 0.95, 8: 1.0, 9: 1.1,
            10: 1.15, 11: 1.2, 12: 1.1
        }
        
        # Tariff volatility index (2020-2026)
        # Higher = more tariff changes
        self.tariff_volatility_index = {
            2020: 0.3,  # Pandemic disruption
            2021: 0.4,  # Supply chain issues
            2022: 0.5,  # Inflation, shipping costs
            2023: 0.6,  # Trade realignment
            2024: 0.8,  # Tariff volatility peak
            2025: 0.9,  # Continued volatility
            2026: 0.7,  # Stabilization
        }
    
    def simulate_trade_flows(self, months: int = 12) -> Dict[str, Any]:
        """
        Simulate trade flows over a period.
        
        Args:
            months: Number of months to simulate
        
        Returns:
            Simulation results
        """
        start_date = datetime(2026, 1, 1)
        
        for month in range(months):
            current_date = start_date + timedelta(days=30 * month)
            month_factor = self.seasonality_factors.get(current_date.month, 1.0)
            
            # Generate shipments for each importer
            for importer in self.importers:
                # Monthly shipments based on profile
                base_shipments = importer.monthly_shipments
                
                # Apply seasonality
                actual_shipments = int(base_shipments * month_factor)
                
                # Add randomness (±20%)
                actual_shipments = int(actual_shipments * random.uniform(0.8, 1.2))
                
                for _ in range(actual_shipments):
                    flow = self._generate_trade_flow(importer, current_date)
                    self.trade_flows.append(flow)
                    
                    # Process through customs
                    self._process_customs_entry(flow)
        
        # Simulate tariff events
        self._simulate_tariff_events()
        
        # Calculate metrics
        self._calculate_metrics()
        
        return {
            "total_flows": len(self.trade_flows),
            "tariff_events": len(self.tariff_events),
            "metrics": asdict(self.metrics)
        }
    
    def _generate_trade_flow(self, importer: ImporterProfile, date: datetime) -> TradeFlow:
        """Generate a single trade flow."""
        # Pick product category based on importer's mix
        categories = list(importer.product_mix.keys())
        probabilities = list(importer.product_mix.values())
        category = random.choices(categories, weights=probabilities)[0]
        
        # Pick origin country
        origin = random.choice(importer.origin_countries)
        
        # Generate HTS code (simplified)
        hts_code = self._generate_hts_code(category, origin)
        
        # Generate value (based on importer profile)
        value = random.gauss(importer.avg_shipment_value, importer.avg_shipment_value * 0.3)
        value = max(value, 10_000)  # Minimum shipment value
        
        # Generate weight (simplified)
        weight = value * random.uniform(0.001, 0.01)  # kg per USD
        
        return TradeFlow(
            id=f"flow_{len(self.trade_flows) + 1}",
            timestamp=date,
            direction=TradeFlowDirection.IMPORT,
            origin_country=origin,
            destination_country="US",
            product_category=category,
            hts_code=hts_code,
            value_usd=round(value, 2),
            weight_kg=round(weight, 2),
            importer_id=importer.id
        )
    
    def _generate_hts_code(self, category: ProductCategory, origin: str) -> str:
        """Generate a realistic HTS code."""
        # Simplified HTS code generation
        # In reality, this would be based on product description
        hts_prefixes = {
            ProductCategory.ELECTRONICS: ["8517", "8471", "8542"],
            ProductCategory.MACHINERY: ["8482", "8483", "8412"],
            ProductCategory.TEXTILES: ["6203", "6204", "6105"],
            ProductCategory.AUTOMOTIVE: ["8708", "8703", "4011"],
            ProductCategory.CHEMICALS: ["2915", "2933", "3824"],
            ProductCategory.FOOD_AGRICULTURE: ["0901", "0902", "2106"],
            ProductCategory.PHARMACEUTICALS: ["3004", "3002", "2941"],
            ProductCategory.CONSUMER_GOODS: ["6307", "9403", "9401"],
            ProductCategory.INDUSTRIAL_SUPPLIES: ["8481", "8482", "7318"],
        }
        
        prefix = random.choice(hts_prefixes.get(category, ["8471"]))
        suffix = f".{random.randint(10, 99)}.{random.randint(0, 9)}"
        return prefix + suffix
    
    def _process_customs_entry(self, flow: TradeFlow):
        """Process a customs entry through the AI system."""
        # AI classification (simulate accuracy)
        # In reality, this would use the LLM fleet
        classification_accuracy = 0.95  # 95% accuracy
        
        if random.random() < classification_accuracy:
            flow.classification_code = flow.hts_code
            flow.classification_confidence = random.uniform(0.85, 0.99)
        else:
            # Misclassification
            flow.classification_code = self._generate_hts_code(
                flow.product_category, flow.origin_country
            )
            flow.classification_confidence = random.uniform(0.5, 0.75)
            flow.classification_error = True
        
        # Duty calculation
        duty_rate = self._get_duty_rate(flow.hts_code, flow.origin_country)
        flow.duty_rate = duty_rate
        flow.duty_amount = round(flow.value_usd * duty_rate, 2)
        
        # Audit flag (5% chance, higher for errors)
        audit_probability = 0.05 if not flow.classification_error else 0.20
        flow.audit_flag = random.random() < audit_probability
        
        flow.status = "cleared"
    
    def _get_duty_rate(self, hts_code: str, origin: str) -> float:
        """Get duty rate for an HTS code and origin."""
        # Base duty rate (simplified)
        base_rates = {
            "8517": 0.0,  # Electronics often duty-free
            "8471": 0.0,  # Computers duty-free
            "8482": 0.025,  # Bearings
            "6203": 0.14,  # Men's suits
            "8708": 0.025,  # Automotive parts
            "3004": 0.0,  # Pharmaceuticals duty-free
        }
        
        # Get prefix
        prefix = hts_code.split(".")[0]
        base_rate = base_rates.get(prefix, 0.05)
        
        # Apply tariff events
        tariff_multiplier = 1.0
        for event in self.tariff_events:
            if hts_code in event.affected_hts_codes and origin in event.affected_countries:
                tariff_multiplier += event.rate_change
        
        return base_rate * tariff_multiplier
    
    def _simulate_tariff_events(self):
        """Simulate tariff change events based on historical patterns."""
        current_year = 2026
        volatility = self.tariff_volatility_index.get(current_year, 0.5)
        
        for event_template in self.HISTORICAL_EVENTS:
            # Check if event should occur
            if random.random() < event_template["probability"] * volatility:
                event = TariffEvent(
                    id=f"tariff_{len(self.tariff_events) + 1}",
                    timestamp=datetime(2026, random.randint(1, 12), random.randint(1, 28)),
                    event_type=event_template["event_type"],
                    affected_hts_codes=event_template["affected_hts_codes"],
                    affected_countries=event_template["affected_countries"],
                    old_rate=0.0,  # Simplified
                    new_rate=event_template["rate_change"],
                    effective_date=datetime(2026, random.randint(1, 12), random.randint(1, 28)),
                    description=f"{event_template['event_type'].value} tariff change",
                    prediction_confidence=random.uniform(0.6, 0.9)
                )
                self.tariff_events.append(event)
    
    def _calculate_metrics(self):
        """Calculate simulation metrics."""
        self.metrics.total_shipments = len(self.trade_flows)
        self.metrics.total_value_usd = sum(f.value_usd for f in self.trade_flows)
        self.metrics.total_duty_paid = sum(f.duty_amount or 0 for f in self.trade_flows)
        
        # Classification accuracy
        correct_classifications = sum(1 for f in self.trade_flows if not f.classification_error)
        self.metrics.classification_accuracy = (
            correct_classifications / len(self.trade_flows) if self.trade_flows else 0.0
        )
        
        # Audit rate
        audited = sum(1 for f in self.trade_flows if f.audit_flag)
        self.metrics.audit_rate = audited / len(self.trade_flows) if self.trade_flows else 0.0
        
        # Tariff events
        self.metrics.tariff_events_triggered = len(self.tariff_events)
        
        # Revenue (per-entry pricing: $15-$50)
        self.metrics.revenue_usd = self.metrics.total_shipments * 35  # Avg $35/entry
        
        # Costs (LLM inference, human brokers for 5% edge cases)
        llm_cost_per_entry = 0.50  # $0.50 per classification
        human_broker_cost = 150  # $150 per edge case
        edge_case_rate = 0.05
        
        self.metrics.costs_usd = (
            self.metrics.total_shipments * llm_cost_per_entry +
            self.metrics.total_shipments * edge_case_rate * human_broker_cost
        )
        
        # Duty drawback (5% of duty paid recovered)
        self.metrics.total_duty_drawback = self.metrics.total_duty_paid * 0.05


def run_world_economy_simulation(
    months: int = 12,
    fleet_router=None,
    chance_o_meter=None
) -> Dict[str, Any]:
    """
    Run a virtual world economy simulation.
    
    Args:
        months: Number of months to simulate
        fleet_router: LLM fleet router for AI tasks
        chance_o_meter: Chance-o-meter for tariff prediction
    
    Returns:
        Simulation results
    """
    print(f"Starting virtual world economy simulation ({months} months)...")
    print("-" * 60)
    
    # Initialize simulation
    sim = VirtualWorldEconomy(
        fleet_router=fleet_router,
        chance_o_meter=chance_o_meter
    )
    print(f"Initialized {len(sim.importers)} importers")
    
    # Run simulation
    results = sim.simulate_trade_flows(months=months)
    
    print(f"\nSimulation Complete:")
    print(f"  Total shipments: {results['total_flows']:,}")
    print(f"  Tariff events: {results['tariff_events']}")
    
    metrics = results["metrics"]
    print(f"\nEconomic Metrics:")
    print(f"  Total value: ${metrics['total_value_usd']:,.2f}")
    print(f"  Total duty paid: ${metrics['total_duty_paid']:,.2f}")
    print(f"  Duty drawback recovered: ${metrics['total_duty_drawback']:,.2f}")
    print(f"  Classification accuracy: {metrics['classification_accuracy']:.1%}")
    print(f"  Audit rate: {metrics['audit_rate']:.1%}")
    
    print(f"\nBusiness Metrics:")
    print(f"  Revenue: ${metrics['revenue_usd']:,.2f}")
    print(f"  Costs: ${metrics['costs_usd']:,.2f}")
    
    # Calculate gross profit and margin
    gross_profit = metrics['revenue_usd'] - metrics['costs_usd']
    gross_margin = gross_profit / metrics['revenue_usd'] if metrics['revenue_usd'] > 0 else 0
    
    print(f"  Gross profit: ${gross_profit:,.2f}")
    print(f"  Gross margin: {gross_margin:.1%}")
    
    return results


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Run virtual world economy simulation")
    parser.add_argument("--months", type=int, default=12, help="Months to simulate")
    
    args = parser.parse_args()
    
    results = run_world_economy_simulation(months=args.months)
    
    # Save results
    output_file = f"simulations/world_economy_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(output_file, "w") as f:
        json.dump(results, f, indent=2, default=str)
    
    print(f"\nResults saved to {output_file}")