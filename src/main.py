"""
Main simulation runner for Service-as-Software freight brokerage.

Orchestrates:
- Market agents (generate RFQs)
- Operator agents (quote, book, track)
- Principal Engineer (audit all submissions)
- Economic simulator (track metrics)
"""

import argparse
import json
from datetime import datetime
from src.fleet.router import FleetRouter
from src.agents.principal_engineer import PrincipalEngineerAgent
from src.economy.freight_brokerage import FreightBrokerageSimulation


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
    parser = argparse.ArgumentParser(description="Run Service-as-Software freight brokerage simulation")
    parser.add_argument("--scenario", default="freight-brokerage", help="Simulation scenario")
    parser.add_argument("--transactions", type=int, default=100, help="Number of transactions to simulate")
    parser.add_argument("--audit", action="store_true", help="Enable Principal Engineer audit")
    
    args = parser.parse_args()
    
    run_simulation(
        scenario=args.scenario,
        transactions=args.transactions,
        audit=args.audit
    )


if __name__ == "__main__":
    main()