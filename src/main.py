"""
Main simulation runner for Service-as-Software.

Supports:
- Freight brokerage simulation (LOADRUNNER)
- Customs-as-a-service world economy simulation
- Fleet-integrated simulation with LLM routing
- Principal Engineer audit mode
"""

import argparse
import json
from datetime import datetime
from src.fleet.router import FleetRouter
from src.agents.principal_engineer import PrincipalEngineerAgent
from src.economy.freight_brokerage import FreightBrokerageSimulation
from src.economy.world_economy import run_world_economy_simulation
from src.economy.fleet_simulation import run_fleet_simulation


def run_fleet_simulation_main(scenario: str, months: int, audit: bool = False):
    """Run the fleet-integrated world economy simulation."""
    
    print(f"Starting fleet-integrated simulation: {scenario}")
    print(f"Months: {months}")
    print(f"Audit mode: {audit}")
    print("-" * 60)
    
    # Initialize fleet router
    print("Connecting to LLM fleet...")
    fleet = FleetRouter()
    health = fleet.health_check()
    print(f"Fleet status: {health}")
    
    # Initialize Principal Engineer
    pe = PrincipalEngineerAgent(llm_router=fleet)
    print("Principal Engineer initialized")
    
    # Initialize chance-o-meter
    from src.prediction.chance_o_meter import ChanceOMeter
    chance_meter = ChanceOMeter(llm_router=fleet)
    print("Chance-o-meter initialized")
    
    print("-" * 60)
    
    # Run fleet simulation
    results = run_fleet_simulation(
        months=months,
        fleet_router=fleet,
        chance_o_meter=chance_meter
    )
    
    print("\n" + "=" * 60)
    print("SIMULATION COMPLETE")
    print("=" * 60)
    
    # Save results
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    output_file = f"simulations/fleet_economy_{timestamp}.json"
    
    with open(output_file, "w") as f:
        json.dump({
            "scenario": scenario,
            "timestamp": datetime.now().isoformat(),
            "results": results
        }, f, indent=2, default=str)
    
    print(f"\nResults saved to {output_file}")


def run_world_economy_simulation_main(scenario: str, months: int, audit: bool = False):
    """Run the world economy simulation for customs-as-a-service."""
    
    print(f"Starting simulation: {scenario}")
    print(f"Months: {months}")
    print(f"Audit mode: {audit}")
    print("-" * 60)
    
    # Initialize fleet router
    print("Connecting to LLM fleet...")
    fleet = FleetRouter()
    health = fleet.health_check()
    print(f"Fleet status: {health}")
    
    # Initialize Principal Engineer
    pe = PrincipalEngineerAgent(llm_router=fleet)
    print("Principal Engineer initialized")
    
    # Initialize chance-o-meter
    from src.prediction.chance_o_meter import ChanceOMeter
    chance_meter = ChanceOMeter(llm_router=fleet)
    print("Chance-o-meter initialized")
    
    print("-" * 60)
    
    # Run simulation
    results = run_world_economy_simulation(
        months=months,
        fleet_router=fleet,
        chance_o_meter=chance_meter
    )
    
    print("\n" + "=" * 60)
    print("SIMULATION COMPLETE")
    print("=" * 60)
    
    # Save results
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    output_file = f"simulations/world_economy_{timestamp}.json"
    
    with open(output_file, "w") as f:
        json.dump({
            "scenario": scenario,
            "timestamp": datetime.now().isoformat(),
            "results": results
        }, f, indent=2, default=str)
    
    print(f"\nResults saved to {output_file}")


def run_simulation(scenario: str, transactions: int, audit: bool = False):
    """Run the freight brokerage simulation."""
    
    print(f"Starting simulation: {scenario}")
    print(f"Transactions: {transactions}")
    print(f"Audit mode: {audit}")
    print("-" * 60)
    
    # Initialize fleet router
    print("Connecting to LLM fleet...")
    fleet = FleetRouter()
    health = fleet.health_check()
    print(f"Fleet status: {health}")
    
    # Initialize Principal Engineer
    pe = PrincipalEngineerAgent(llm_router=fleet)
    print("Principal Engineer initialized")
    
    # Initialize simulation
    sim = FreightBrokerageSimulation(
        fleet_router=fleet,
        principal_engineer=pe if audit else None
    )
    print("Freight brokerage simulation ready")
    print("-" * 60)
    
    # Run in batches
    batch_size = 10
    batches_run = 0
    
    while len(sim.transactions) < transactions:
        remaining = transactions - len(sim.transactions)
        current_batch = min(batch_size, remaining)
        
        print(f"\nBatch {batches_run + 1}: {current_batch} transactions")
        result = sim.run_transaction_batch(current_batch)
        
        metrics = result["metrics"]
        print(f"  Transactions: {metrics['total_transactions']}")
        print(f"  Revenue: ${metrics['total_revenue']:,.2f}")
        print(f"  Gross Margin: {metrics['gross_margin']:.1%}")
        
        if audit and "audit_findings" in result:
            findings = result["audit_findings"]
            if findings:
                print(f"  Principal Engineer findings: {len(findings)}")
                for f in findings[:3]:  # Show first 3
                    print(f"    [{f['severity']}] {f['message']}")
        
        batches_run += 1
    
    print("\n" + "=" * 60)
    print("SIMULATION COMPLETE")
    print("=" * 60)
    
    final_metrics = sim.get_metrics()
    print(f"\nFinal Metrics:")
    print(f"  Total Transactions: {final_metrics['total_transactions']}")
    print(f"  Total Revenue: ${final_metrics['total_revenue']:,.2f}")
    print(f"  Total Costs: ${final_metrics['total_costs']:,.2f}")
    print(f"  Gross Profit: ${final_metrics['gross_profit']:,.2f}")
    print(f"  Gross Margin: {final_metrics['gross_margin']:.1%}")
    print(f"  Avg Revenue/Load: ${final_metrics['avg_revenue_per_load']:,.2f}")
    
    if audit:
        report = pe.generate_audit_report()
        print(f"\nPrincipal Engineer Audit Report:")
        print(f"  Total Findings: {report['total_findings']}")
        print(f"  Critical: {report['by_severity']['critical']}")
        print(f"  Warning: {report['by_severity']['warning']}")
        print(f"  Info: {report['by_severity']['info']}")
        
        # Save audit report
        with open(f"simulations/audit_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json", "w") as f:
            json.dump(report, f, indent=2)
        print(f"\nAudit report saved to simulations/")
    
    # Save simulation results
    with open(f"simulations/results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json", "w") as f:
        json.dump({
            "scenario": scenario,
            "timestamp": datetime.now().isoformat(),
            "metrics": final_metrics,
            "transactions": sim.transactions[:100]  # First 100 for analysis
        }, f, indent=2)
    print(f"Simulation results saved to simulations/")


def main():
    parser = argparse.ArgumentParser(description="Service-as-Software simulation runner")
    parser.add_argument(
        "--mode",
        choices=["freight", "world-economy", "fleet"],
        default="world-economy",
        help="Simulation mode: freight (LOADRUNNER), world-economy (customs-as-a-service), or fleet (LLM-integrated)"
    )
    parser.add_argument("--scenario", default="baseline", help="Simulation scenario name")
    parser.add_argument("--months", type=int, default=12, help="Months to simulate (world-economy/fleet modes)")
    parser.add_argument("--transactions", type=int, default=100, help="Number of transactions (freight mode)")
    parser.add_argument("--audit", action="store_true", help="Enable Principal Engineer audit")
    
    args = parser.parse_args()
    
    if args.mode == "freight":
        run_simulation(
            scenario=args.scenario,
            transactions=args.transactions,
            audit=args.audit
        )
    elif args.mode == "world-economy":
        run_world_economy_simulation_main(
            scenario=args.scenario,
            months=args.months,
            audit=args.audit
        )
    elif args.mode == "fleet":
        run_fleet_simulation_main(
            scenario=args.scenario,
            months=args.months,
            audit=args.audit
        )


if __name__ == "__main__":
    main()