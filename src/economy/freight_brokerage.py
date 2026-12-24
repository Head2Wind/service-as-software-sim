"""
Freight Brokerage Simulation (LOADRUNNER)

Simulates a test economy for AI-powered freight brokerage:
- Market agents generate shipper RFQs
- Operator agents quote, book, and track loads
- External agents act as carriers
- Principal Engineer audits all transactions
"""

import random
import json
from typing import Dict, List, Any
from datetime import datetime, timedelta


class FreightBrokerageSimulation:
    """Simulates freight brokerage transactions."""
    
    def __init__(self, fleet_router=None, principal_engineer=None):
        self.fleet_router = fleet_router
        self.principal_engineer = principal_engineer
        self.transactions: List[Dict[str, Any]] = []
        self.revenue = 0.0
        self.costs = 0.0
    
    def generate_rfq(self) -> Dict[str, Any]:
        """Generate a random shipper RFQ (Request for Quote)."""
        lanes = [
            ("Chicago, IL", "Los Angeles, CA"),
            ("New York, NY", "Miami, FL"),
            ("Seattle, WA", "Denver, CO"),
            ("Atlanta, GA", "Dallas, TX"),
            ("Boston, MA", "Phoenix, AZ")
        ]
        
        origin, destination = random.choice(lanes)
        weight = random.randint(5000, 45000)  # lbs
        equipment = random.choice(["dry_van", "reefer", "flatbed"])
        
        return {
            "id": f"rfq_{len(self.transactions) + 1}",
            "timestamp": datetime.now().isoformat(),
            "origin": origin,
            "destination": destination,
            "weight_lbs": weight,
            "equipment_type": equipment,
            "pickup_date": (datetime.now() + timedelta(days=random.randint(1, 7))).isoformat(),
            "status": "open"
        }
    
    def quote_load(self, rfq: Dict[str, Any]) -> Dict[str, Any]:
        """
        AI agent quotes a load.
        
        In production, this would use LLM to:
        - Analyze lane profitability
        - Check carrier availability
        - Price competitively
        """
        # Simplified pricing model for simulation
        base_rate_per_mile = 2.50  # $/mile
        distance_miles = random.randint(500, 2000)  # Simplified
        
        rate = base_rate_per_mile * distance_miles
        margin = random.uniform(0.15, 0.25)  # 15-25% gross margin
        
        return {
            "rfq_id": rfq["id"],
            "quoted_rate": round(rate, 2),
            "estimated_cost": round(rate * (1 - margin), 2),
            "margin": round(margin, 3),
            "timestamp": datetime.now().isoformat()
        }
    
    def book_load(self, rfq: Dict[str, Any], quote: Dict[str, Any]) -> Dict[str, Any]:
        """Book the load with a carrier."""
        return {
            "transaction_id": f"load_{len(self.transactions) + 1}",
            "rfq_id": rfq["id"],
            "status": "booked",
            "carrier_id": f"carrier_{random.randint(1, 100)}",
            "revenue": quote["quoted_rate"],
            "cost": quote["estimated_cost"],
            "gross_profit": round(quote["quoted_rate"] - quote["estimated_cost"], 2),
            "timestamp": datetime.now().isoformat()
        }
    
    def run_transaction_batch(self, batch_size: int = 10) -> Dict[str, Any]:
        """Run a batch of freight transactions."""
        batch_results = []
        
        for i in range(batch_size):
            # Generate RFQ
            rfq = self.generate_rfq()
            
            # Quote
            quote = self.quote_load(rfq)
            
            # Book (simulate 80% acceptance rate)
            if random.random() < 0.8:
                transaction = self.book_load(rfq, quote)
                self.transactions.append(transaction)
                self.revenue += transaction["revenue"]
                self.costs += transaction["cost"]
                batch_results.append(transaction)
            else:
                batch_results.append({"rfq_id": rfq["id"], "status": "not_accepted"})
        
        # Audit with Principal Engineer
        if self.principal_engineer:
            audit_findings = self.principal_engineer.audit_submission(
                submission_type="economic_assumption",
                content={
                    "batch_size": batch_size,
                    "total_revenue": self.revenue,
                    "total_costs": self.costs,
                    "gross_margin": (self.revenue - self.costs) / self.revenue if self.revenue > 0 else 0
                }
            )
            return {
                "batch_results": batch_results,
                "audit_findings": [f.to_dict() for f in audit_findings],
                "metrics": self.get_metrics()
            }
        
        return {
            "batch_results": batch_results,
            "metrics": self.get_metrics()
        }
    
    def get_metrics(self) -> Dict[str, Any]:
        """Get current simulation metrics."""
        gross_profit = self.revenue - self.costs
        gross_margin = gross_profit / self.revenue if self.revenue > 0 else 0
        
        return {
            "total_transactions": len(self.transactions),
            "total_revenue": round(self.revenue, 2),
            "total_costs": round(self.costs, 2),
            "gross_profit": round(gross_profit, 2),
            "gross_margin": round(gross_margin, 3),
            "avg_revenue_per_load": round(self.revenue / len(self.transactions), 2) if self.transactions else 0
        }