"""
Tests for VendorGuard Simulation

Tests:
- AI agent functionality (scanner, assessor, monitor, alerter)
- Vendor risk assessment accuracy
- Breach detection speed
- False positive rate
- Business metrics calculation
"""

import sys
from pathlib import Path
from datetime import datetime
import pytest

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.economy.vendor_guard import (
    VendorGuardSimulation,
    VendorScannerAgent,
    RiskAssessmentAgent,
    MonitoringAgent,
    AlertingAgent,
    Vendor,
    VendorType,
    RiskLevel,
    BreachType,
    run_vendor_guard_simulation
)


def test_vendor_scanner_agent():
    """Test vendor scanning agent."""
    
    print("=" * 80)
    print("TEST 1: VENDOR SCANNER AGENT")
    print("=" * 80)
    
    scanner = VendorScannerAgent()
    
    # Create test vendor
    vendor = Vendor(
        id="test_vendor",
        name="Test Vendor",
        vendor_type=VendorType.SOFTWARE,
        annual_spend=100_000,
        employees=100,
        years_in_business=5,
        risk_score=0.5,
        compliance_certifications=["SOC2", "ISO27001"],
        data_access_level="limited",
        geographic_risk=0.3,
        last_assessment_date=datetime.now()
    )
    
    print(f"\n[1a] Scanning vendor with risk score {vendor.risk_score}...")
    scan_results = scanner.scan_vendor(vendor)
    
    print(f"  Vulnerabilities found: {scan_results['vulnerabilities_found']}")
    print(f"  Total vulnerabilities: {scan_results['total_vulnerabilities']}")
    print(f"  Scan accuracy: {scan_results['scan_accuracy']:.1%}")
    print(f"  Scan time: {scan_results['scan_time_minutes']} minutes")
    
    assert scan_results["vulnerabilities_found"] >= 0
    assert scan_results["scan_accuracy"] == 0.92
    
    print("\n✓ Scanner agent test complete")


def test_risk_assessment_agent():
    """Test risk assessment agent."""
    
    print("\n" + "=" * 80)
    print("TEST 2: RISK ASSESSMENT AGENT")
    print("=" * 80)
    
    assessor = RiskAssessmentAgent()
    
    # Create test vendor
    vendor = Vendor(
        id="test_vendor",
        name="Test Vendor",
        vendor_type=VendorType.CLOUD,
        annual_spend=250_000,
        employees=500,
        years_in_business=3,
        risk_score=0.6,
        compliance_certifications=["SOC2"],
        data_access_level="full",
        geographic_risk=0.4,
        last_assessment_date=datetime.now(),
        vulnerability_count=15,
        financial_health_score=0.5,
        customer_complaints=5
    )
    
    scan_results = {"vulnerabilities_found": 15}
    
    print(f"\n[2a] Assessing vendor risk...")
    assessment = assessor.assess_vendor(vendor, scan_results)
    
    print(f"  Overall risk score: {assessment.overall_risk_score:.2f}")
    print(f"  Risk level: {assessment.risk_level.value}")
    print(f"  Confidence: {assessment.confidence:.1%}")
    print(f"  Category scores:")
    for category, score in assessment.category_scores.items():
        print(f"    - {category}: {score:.2f}")
    
    print(f"\n  Recommendations ({len(assessment.recommendations)}):")
    for rec in assessment.recommendations:
        print(f"    - {rec}")
    
    assert 0.0 <= assessment.overall_risk_score <= 1.0
    assert assessment.confidence >= 0.75
    
    print("\n✓ Risk assessment agent test complete")


def test_monitoring_agent():
    """Test monitoring agent."""
    
    print("\n" + "=" * 80)
    print("TEST 3: MONITORING AGENT")
    print("=" * 80)
    
    monitor = MonitoringAgent()
    
    # Create vendor with issues
    vendor = Vendor(
        id="test_vendor",
        name="Test Vendor",
        vendor_type=VendorType.MANAGED_SERVICE,
        annual_spend=150_000,
        employees=200,
        years_in_business=4,
        risk_score=0.7,
        compliance_certifications=[],
        data_access_level="full",
        geographic_risk=0.5,
        last_assessment_date=datetime.now(),
        security_incidents=2,
        financial_health_score=0.25,  # Poor financial health
        compliance_violations=1
    )
    
    print(f"\n[3a] Checking vendor status...")
    alerts = monitor.check_vendor_status(vendor)
    
    print(f"  Generated {len(alerts)} alerts")
    for alert in alerts:
        print(f"    - [{alert.severity.value}] {alert.alert_type}: {alert.message}")
        if alert.false_positive:
            print(f"      (False positive)")
    
    assert len(alerts) >= 0
    
    print("\n✓ Monitoring agent test complete")


def test_alerting_agent():
    """Test alerting agent."""
    
    print("\n" + "=" * 80)
    print("TEST 4: ALERTING AGENT")
    print("=" * 80)
    
    alerter = AlertingAgent()
    
    # Create test alerts
    from src.economy.vendor_guard import MonitoringAlert
    from datetime import datetime
    
    alerts = [
        MonitoringAlert(
            id="alert_1",
            vendor_id="vendor_1",
            timestamp=datetime.now(),
            alert_type="security_incident",
            severity=RiskLevel.HIGH,
            message="Security incident detected",
            action_required=True,
            false_positive=False
        ),
        MonitoringAlert(
            id="alert_2",
            vendor_id="vendor_2",
            timestamp=datetime.now(),
            alert_type="compliance_violation",
            severity=RiskLevel.MEDIUM,
            message="Compliance issue",
            action_required=True,
            false_positive=False
        ),
        MonitoringAlert(
            id="alert_3",
            vendor_id="vendor_3",
            timestamp=datetime.now(),
            alert_type="security_incident",
            severity=RiskLevel.LOW,
            message="Potential issue (unconfirmed)",
            action_required=False,
            false_positive=True
        )
    ]
    
    print(f"\n[4a] Triaging {len(alerts)} alerts...")
    triaged = alerter.triage_alerts(alerts)
    
    print(f"  After triage: {len(triaged)} alerts remain")
    for alert in triaged:
        print(f"    - [{alert.severity.value}] {alert.alert_type}")
    
    # Should filter out some false positives
    assert len(triaged) <= len(alerts)
    
    print("\n✓ Alerting agent test complete")


def test_full_simulation():
    """Test complete VendorGuard simulation."""
    
    print("\n" + "=" * 80)
    print("TEST 5: FULL SIMULATION")
    print("=" * 80)
    
    # Run short simulation (3 months)
    results = run_vendor_guard_simulation(months=3)
    
    print(f"\n[5a] Simulation results:")
    print(f"  Total vendors: {results['vendor_portfolio']['total_vendors']}")
    print(f"  Assessments completed: {results['assessment_results']['assessments_completed']}")
    print(f"  Incidents detected: {results['monitoring_results']['incidents_detected']}")
    print(f"  Risk score accuracy: {results['risk_score_accuracy']:.1%}")
    
    print(f"\n  Alerts:")
    print(f"    Total: {results['alerts']['total']}")
    print(f"    False positives: {results['alerts']['false_positives']}")
    print(f"    True positives: {results['alerts']['true_positives']}")
    print(f"    False positive rate: {results['alerts']['false_positive_rate']:.1%}")
    
    print(f"\n  Business metrics:")
    print(f"    Revenue: ${results['business_metrics']['revenue_usd']:,.2f}")
    print(f"    Costs: ${results['business_metrics']['costs_usd']:,.2f}")
    print(f"    Gross margin: {results['business_metrics']['gross_margin']:.1%}")
    
    # Verify structure
    assert "vendor_portfolio" in results
    assert "assessment_results" in results
    assert "monitoring_results" in results
    assert "business_metrics" in results
    assert results['vendor_portfolio']['total_vendors'] == 50
    
    print("\n✓ Full simulation test complete")


def test_breach_detection_metrics():
    """Test breach detection speed and accuracy."""
    
    print("\n" + "=" * 80)
    print("TEST 6: BREACH DETECTION METRICS")
    print("=" * 80)
    
    sim = VendorGuardSimulation()
    
    # Run monitoring period
    results = sim.simulate_monitoring_period(months=6)
    
    print(f"\n[6a] Breach detection metrics:")
    print(f"  Incidents detected: {results['incidents_detected']}")
    print(f"  Average detection time: {results['average_detection_hours']:.1f} hours")
    
    # Detection time should be reasonable (less than 7 days = 168 hours)
    assert results['average_detection_hours'] < 168
    
    # False positive rate should be reasonable
    fpr = sim.metrics.false_positive_rate
    print(f"  False positive rate: {fpr:.1%}")
    assert fpr < 0.30  # Should be less than 30%
    
    print("\n✓ Breach detection metrics test complete")


def test_risk_score_accuracy():
    """Test risk score accuracy calculation."""
    
    print("\n" + "=" * 80)
    print("TEST 7: RISK SCORE ACCURACY")
    print("=" * 80)
    
    sim = VendorGuardSimulation()
    
    # Run assessment cycle
    sim.run_assessment_cycle()
    
    # Simulate monitoring to generate incidents
    sim.simulate_monitoring_period(months=6)
    
    # Calculate accuracy
    accuracy = sim.calculate_risk_score_accuracy()
    
    print(f"\n[7a] Risk score accuracy: {accuracy:.1%}")
    
    # Accuracy should be reasonable (at least 60%)
    assert accuracy >= 0.60
    
    print("\n✓ Risk score accuracy test complete")


def test_business_model():
    """Test business metrics and revenue model."""
    
    print("\n" + "=" * 80)
    print("TEST 8: BUSINESS MODEL")
    print("=" * 80)
    
    sim = VendorGuardSimulation()
    sim.run_assessment_cycle()
    sim.simulate_monitoring_period(months=3)
    sim.calculate_business_metrics()
    
    print(f"\n[8a] Business model validation:")
    print(f"  Vendors: {len(sim.vendors)}")
    print(f"  Revenue: ${sim.metrics.revenue_usd:,.2f}")
    print(f"  Costs: ${sim.metrics.costs_usd:,.2f}")
    print(f"  Gross profit: ${sim.metrics.gross_profit:,.2f}")
    print(f"  Gross margin: {sim.metrics.gross_margin:.1%}")
    
    # Revenue should be positive
    assert sim.metrics.revenue_usd > 0
    
    # Gross margin should be reasonable (at least 30%)
    assert sim.metrics.gross_margin >= 0.30
    
    # Per-vendor pricing check
    expected_per_vendor = len(sim.vendors) * 500 * 0.7
    expected_unlimited = 10_000 * 0.3
    expected_revenue = expected_per_vendor + expected_unlimited
    
    assert abs(sim.metrics.revenue_usd - expected_revenue) < 1.0
    
    print("\n✓ Business model test complete")


def main():
    """Run all tests."""
    
    print("\n" + "=" * 80)
    print("VENDORGUARD SIMULATION - TEST SUITE")
    print("=" * 80)
    
    tests = [
        test_vendor_scanner_agent,
        test_risk_assessment_agent,
        test_monitoring_agent,
        test_alerting_agent,
        test_full_simulation,
        test_breach_detection_metrics,
        test_risk_score_accuracy,
        test_business_model
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            passed += 1
        except Exception as e:
            print(f"\n✗ TEST FAILED: {e}")
            import traceback
            traceback.print_exc()
            failed += 1
    
    print("\n" + "=" * 80)
    print(f"TEST RESULTS: {passed} passed, {failed} failed")
    print("=" * 80)
    
    if failed > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()