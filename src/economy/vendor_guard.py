"""
VendorGuard: AI-Powered Vendor Risk Assessment and Monitoring Simulation

Models vendor risk assessment for mid-market companies with:
- Vendor onboarding and risk scoring (AI agents)
- Continuous monitoring (security breaches, compliance changes, financial health)
- Breach detection speed and false positive rate
- Risk score accuracy tracking
- Multi-agent system for scanning, assessment, monitoring, and alerting

Target: Mid-market companies (500-5000 employees) lacking security teams
Revenue model: $500/vendor/year or $10K/year unlimited
"""

import random
import json
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
from enum import Enum


class VendorType(Enum):
    SOFTWARE = "software"
    HARDWARE = "hardware"
    SERVICES = "services"
    CLOUD = "cloud"
    MANAGED_SERVICE = "managed_service"
    CONSULTING = "consulting"


class RiskCategory(Enum):
    SECURITY = "security"
    COMPLIANCE = "compliance"
    FINANCIAL = "financial"
    OPERATIONAL = "operational"
    REPUTATIONAL = "reputational"


class RiskLevel(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class BreachType(Enum):
    DATA_BREACH = "data_breach"
    SECURITY_VULNERABILITY = "security_vulnerability"
    COMPLIANCE_VIOLATION = "compliance_violation"
    FINANCIAL_INSTABILITY = "financial_instability"
    SERVICE_OUTAGE = "service_outage"


@dataclass
class Vendor:
    """Represents a vendor being monitored."""
    id: str
    name: str
    vendor_type: VendorType
    annual_spend: float
    employees: int
    years_in_business: int
    risk_score: float  # 0-1, higher = riskier
    compliance_certifications: List[str]
    data_access_level: str  # "none", "limited", "full"
    geographic_risk: float  # 0-1, higher = riskier
    last_assessment_date: datetime
    status: str = "active"
    
    # Monitoring data
    security_incidents: int = 0
    compliance_violations: int = 0
    financial_health_score: float = 0.5  # 0-1, higher = healthier
    monitoring_score: float = 0.5  # 0-1, higher = better monitored
    
    # Risk factors
    vulnerability_count: int = 0
    breach_history: int = 0
    customer_complaints: int = 0


@dataclass
class SecurityIncident:
    """Represents a security incident or breach."""
    id: str
    vendor_id: str
    timestamp: datetime
    breach_type: BreachType
    severity: RiskLevel
    detected_by: str  # "vendor", "customer", "security_researcher", "monitoring"
    description: str
    impact_scope: str  # "none", "limited", "widespread"
    resolved: bool = False
    resolution_time_hours: Optional[float] = None


@dataclass
class RiskAssessment:
    """Represents a completed risk assessment."""
    vendor_id: str
    assessment_date: datetime
    overall_risk_score: float
    category_scores: Dict[str, float]
    risk_level: RiskLevel
    recommendations: List[str]
    confidence: float  # 0-1, confidence in assessment accuracy


@dataclass
class MonitoringAlert:
    """Represents an alert from continuous monitoring."""
    id: str
    vendor_id: str
    timestamp: datetime
    alert_type: str
    severity: RiskLevel
    message: str
    action_required: bool
    false_positive: bool = False


@dataclass
class SimulationMetrics:
    """Simulation performance metrics."""
    total_vendors: int = 0
    total_assessments: int = 0
    total_incidents_detected: int = 0
    false_positives: int = 0
    true_positives: int = 0
    average_breach_detection_hours: float = 0.0
    average_risk_score_accuracy: float = 0.0
    average_assessment_time_minutes: float = 0.0
    revenue_usd: float = 0.0
    costs_usd: float = 0.0
    
    @property
    def false_positive_rate(self) -> float:
        total = self.false_positives + self.true_positives
        return self.false_positives / total if total > 0 else 0.0
    
    @property
    def gross_profit(self) -> float:
        return self.revenue_usd - self.costs_usd
    
    @property
    def gross_margin(self) -> float:
        if self.revenue_usd == 0:
            return 0.0
        return self.gross_profit / self.revenue_usd


class VendorScannerAgent:
    """AI Agent for scanning vendor security posture."""
    
    def __init__(self):
        self.scan_accuracy = 0.92  # 92% accuracy in detecting vulnerabilities
        self.scan_time_minutes = 15  # Average time per scan
    
    def scan_vendor(self, vendor: Vendor) -> Dict[str, Any]:
        """Scan vendor for security vulnerabilities."""
        # Simulate finding vulnerabilities
        # Higher risk vendors have more vulnerabilities
        base_vulns = int(vendor.risk_score * 20)
        actual_vulns = random.randint(base_vulns - 2, base_vulns + 5)
        actual_vulns = max(0, actual_vulns)
        
        # Detection accuracy
        detected_vulns = int(actual_vulns * self.scan_accuracy)
        
        return {
            "vulnerabilities_found": detected_vulns,
            "total_vulnerabilities": actual_vulns,
            "scan_accuracy": self.scan_accuracy,
            "scan_time_minutes": self.scan_time_minutes
        }


class RiskAssessmentAgent:
    """AI Agent for comprehensive risk assessment."""
    
    def __init__(self):
        self.assessment_accuracy = 0.88  # 88% accuracy in risk scoring
        self.assessment_time_minutes = 45  # Average time per assessment
    
    def assess_vendor(self, vendor: Vendor, scan_results: Dict[str, Any]) -> RiskAssessment:
        """Perform comprehensive risk assessment."""
        
        # Calculate category scores
        security_score = min(1.0, (vendor.vulnerability_count / 50) * 0.6 + vendor.risk_score * 0.4)
        compliance_score = max(0.0, 1.0 - len(vendor.compliance_certifications) * 0.15)
        financial_score = 1.0 - vendor.financial_health_score
        operational_score = min(1.0, vendor.customer_complaints / 20)
        reputational_score = min(1.0, vendor.security_incidents / 5)
        
        category_scores = {
            RiskCategory.SECURITY: security_score,
            RiskCategory.COMPLIANCE: compliance_score,
            RiskCategory.FINANCIAL: financial_score,
            RiskCategory.OPERATIONAL: operational_score,
            RiskCategory.REPUTATIONAL: reputational_score
        }
        
        # Weighted overall score
        weights = {
            RiskCategory.SECURITY: 0.35,
            RiskCategory.COMPLIANCE: 0.20,
            RiskCategory.FINANCIAL: 0.20,
            RiskCategory.OPERATIONAL: 0.15,
            RiskCategory.REPUTATIONAL: 0.10
        }
        
        overall_score = sum(
            category_scores[cat] * weights[cat] 
            for cat in category_scores
        )
        
        # Determine risk level
        if overall_score < 0.3:
            risk_level = RiskLevel.LOW
        elif overall_score < 0.5:
            risk_level = RiskLevel.MEDIUM
        elif overall_score < 0.7:
            risk_level = RiskLevel.HIGH
        else:
            risk_level = RiskLevel.CRITICAL
        
        # Generate recommendations
        recommendations = []
        if security_score > 0.6:
            recommendations.append("Require additional security controls")
        if compliance_score > 0.5:
            recommendations.append("Obtain missing compliance certifications")
        if financial_score > 0.6:
            recommendations.append("Monitor financial stability quarterly")
        if operational_score > 0.5:
            recommendations.append("Request service level improvement plan")
        
        # Simulate assessment confidence
        confidence = random.uniform(0.75, 0.95)
        
        return RiskAssessment(
            vendor_id=vendor.id,
            assessment_date=datetime.now(),
            overall_risk_score=overall_score,
            category_scores={k.value: v for k, v in category_scores.items()},
            risk_level=risk_level,
            recommendations=recommendations,
            confidence=confidence
        )


class MonitoringAgent:
    """AI Agent for continuous vendor monitoring."""
    
    def __init__(self):
        self.monitoring_frequency_days = 7  # Weekly monitoring
        self.alert_accuracy = 0.85  # 85% accuracy in alerting (15% false positive rate)
    
    def check_vendor_status(self, vendor: Vendor) -> List[MonitoringAlert]:
        """Check vendor status and generate alerts if needed."""
        alerts = []
        
        # Check for security incidents
        if vendor.security_incidents > 0:
            if random.random() < self.alert_accuracy:
                alerts.append(MonitoringAlert(
                    id=f"alert_{vendor.id}_{len(alerts)}",
                    vendor_id=vendor.id,
                    timestamp=datetime.now(),
                    alert_type="security_incident",
                    severity=RiskLevel.HIGH,
                    message=f"Vendor has {vendor.security_incidents} unresolved security incidents",
                    action_required=True,
                    false_positive=False
                ))
            else:
                # False positive
                alerts.append(MonitoringAlert(
                    id=f"alert_{vendor.id}_{len(alerts)}",
                    vendor_id=vendor.id,
                    timestamp=datetime.now(),
                    alert_type="security_incident",
                    severity=RiskLevel.MEDIUM,
                    message="Potential security incident (unconfirmed)",
                    action_required=False,
                    false_positive=True
                ))
        
        # Check financial health
        if vendor.financial_health_score < 0.3:
            alerts.append(MonitoringAlert(
                id=f"alert_{vendor.id}_{len(alerts)}",
                vendor_id=vendor.id,
                timestamp=datetime.now(),
                alert_type="financial_warning",
                severity=RiskLevel.HIGH,
                message="Vendor financial health deteriorating",
                action_required=True,
                false_positive=False
            ))
        
        # Check compliance
        if vendor.compliance_violations > 0:
            alerts.append(MonitoringAlert(
                id=f"alert_{vendor.id}_{len(alerts)}",
                vendor_id=vendor.id,
                timestamp=datetime.now(),
                alert_type="compliance_violation",
                severity=RiskLevel.MEDIUM,
                message=f"Vendor has {vendor.compliance_violations} compliance violations",
                action_required=True,
                false_positive=False
            ))
        
        return alerts


class AlertingAgent:
    """AI Agent for triaging and prioritizing alerts."""
    
    def __init__(self):
        self.triage_accuracy = 0.90  # 90% accuracy in alert triage
    
    def triage_alerts(self, alerts: List[MonitoringAlert]) -> List[MonitoringAlert]:
        """Triage and prioritize alerts."""
        
        # Remove false positives with high confidence
        filtered_alerts = []
        for alert in alerts:
            if alert.false_positive and random.random() < self.triage_accuracy:
                # Correctly identified as false positive
                continue
            filtered_alerts.append(alert)
        
        # Sort by severity
        severity_order = {
            RiskLevel.CRITICAL: 0,
            RiskLevel.HIGH: 1,
            RiskLevel.MEDIUM: 2,
            RiskLevel.LOW: 3
        }
        
        filtered_alerts.sort(key=lambda a: severity_order[a.severity])
        
        return filtered_alerts


class VendorGuardSimulation:
    """
    Simulates VendorGuard service for mid-market companies.
    
    Models:
    - Vendor portfolio management
    - AI-powered risk assessments
    - Continuous monitoring
    - Breach detection
    - Alert generation and triage
    """
    
    def __init__(self):
        self.vendors: List[Vendor] = []
        self.incidents: List[SecurityIncident] = []
        self.assessments: List[RiskAssessment] = []
        self.alerts: List[MonitoringAlert] = []
        self.metrics = SimulationMetrics()
        
        # Initialize AI agents
        self.scanner = VendorScannerAgent()
        self.assessor = RiskAssessmentAgent()
        self.monitor = MonitoringAgent()
        self.alerter = AlertingAgent()
        
        # Initialize vendor portfolio
        self._initialize_vendor_portfolio()
    
    def _initialize_vendor_portfolio(self):
        """Create realistic vendor portfolio for mid-market company."""
        
        vendor_types = list(VendorType)
        compliance_certs = [
            "SOC2", "ISO27001", "HIPAA", "PCI-DSS", 
            "FedRAMP", "CSA STAR", "GDPR", "NIST"
        ]
        data_access_levels = ["none", "limited", "full"]
        
        # Create 50 vendors (realistic for mid-market)
        for i in range(50):
            vendor_type = random.choice(vendor_types)
            
            # Risk score based on vendor type and characteristics
            base_risk = {
                VendorType.CLOUD: 0.4,
                VendorType.SOFTWARE: 0.3,
                VendorType.MANAGED_SERVICE: 0.5,
                VendorType.HARDWARE: 0.2,
                VendorType.SERVICES: 0.35,
                VendorType.CONSULTING: 0.25
            }[vendor_type]
            
            risk_score = min(1.0, max(0.0, random.gauss(base_risk, 0.15)))
            
            # Compliance certifications (more likely for mature vendors)
            num_certs = random.randint(0, 4)
            certs = random.sample(compliance_certs, num_certs)
            
            vendor = Vendor(
                id=f"vendor_{i+1}",
                name=f"Vendor {i+1}",
                vendor_type=vendor_type,
                annual_spend=random.uniform(10_000, 500_000),
                employees=random.randint(10, 5000),
                years_in_business=random.randint(1, 20),
                risk_score=risk_score,
                compliance_certifications=certs,
                data_access_level=random.choice(data_access_levels),
                geographic_risk=random.uniform(0.1, 0.8),
                last_assessment_date=datetime.now() - timedelta(days=random.randint(30, 365)),
                financial_health_score=random.uniform(0.3, 0.9),
                monitoring_score=random.uniform(0.4, 0.9)
            )
            
            self.vendors.append(vendor)
    
    def run_assessment_cycle(self) -> Dict[str, Any]:
        """Run a full assessment cycle for all vendors."""
        
        print("Running vendor assessment cycle...")
        print("-" * 60)
        
        assessments_completed = 0
        total_scan_time = 0
        total_assessment_time = 0
        
        for vendor in self.vendors:
            # Scan vendor
            scan_results = self.scanner.scan_vendor(vendor)
            vendor.vulnerability_count = scan_results["vulnerabilities_found"]
            total_scan_time += scan_results["scan_time_minutes"]
            
            # Assess risk
            assessment = self.assessor.assess_vendor(vendor, scan_results)
            self.assessments.append(assessment)
            
            # Update vendor risk score based on assessment
            # Simulate assessment accuracy (88% correct)
            if random.random() < self.assessor.assessment_accuracy:
                vendor.risk_score = assessment.overall_risk_score
            
            assessments_completed += 1
            total_assessment_time += self.assessor.assessment_time_minutes
            
            # Update last assessment date
            vendor.last_assessment_date = datetime.now()
        
        self.metrics.total_assessments = assessments_completed
        self.metrics.average_assessment_time_minutes = (
            (total_scan_time + total_assessment_time) / assessments_completed
            if assessments_completed > 0 else 0
        )
        
        print(f"Completed {assessments_completed} vendor assessments")
        print(f"Average assessment time: {self.metrics.average_assessment_time_minutes:.1f} minutes")
        
        return {
            "assessments_completed": assessments_completed,
            "average_time_minutes": self.metrics.average_assessment_time_minutes
        }
    
    def simulate_monitoring_period(self, months: int = 12) -> Dict[str, Any]:
        """Simulate continuous monitoring over a period."""
        
        print(f"\nSimulating monitoring period ({months} months)...")
        print("-" * 60)
        
        incidents_detected = 0
        false_positives = 0
        true_positives = 0
        breach_detection_times = []
        
        # Simulate monthly monitoring
        for month in range(months):
            current_date = datetime(2026, 1, 1) + timedelta(days=30 * month)
            
            # Each vendor has a chance of experiencing issues
            for vendor in self.vendors:
                # Probability of incidents based on risk score
                incident_probability = vendor.risk_score * 0.15  # Max 15% per month
                
                if random.random() < incident_probability:
                    # Vendor experiences a security incident
                    breach_type = random.choice(list(BreachType))
                    severity = random.choices(
                        [RiskLevel.LOW, RiskLevel.MEDIUM, RiskLevel.HIGH, RiskLevel.CRITICAL],
                        weights=[0.4, 0.35, 0.2, 0.05]
                    )[0]
                    
                    # Detection time (hours) - depends on monitoring quality
                    # Better monitored vendors detected faster
                    base_detection_hours = 72  # 3 days baseline
                    detection_hours = base_detection_hours * (1.5 - vendor.monitoring_score)
                    detection_hours = max(1, detection_hours * random.uniform(0.5, 2.0))
                    
                    incident = SecurityIncident(
                        id=f"incident_{len(self.incidents) + 1}",
                        vendor_id=vendor.id,
                        timestamp=current_date + timedelta(hours=detection_hours),
                        breach_type=breach_type,
                        severity=severity,
                        detected_by="monitoring",
                        description=f"{breach_type.value} at {vendor.name}",
                        impact_scope=random.choice(["none", "limited", "widespread"]),
                        resolved=False
                    )
                    
                    self.incidents.append(incident)
                    incidents_detected += 1
                    breach_detection_times.append(detection_hours)
                    
                    # Update vendor stats
                    vendor.security_incidents += 1
                    vendor.breach_history += 1
                
                # Random compliance violations
                if random.random() < 0.05:  # 5% chance per month
                    vendor.compliance_violations += 1
                
                # Financial health changes
                vendor.financial_health_score += random.uniform(-0.1, 0.1)
                vendor.financial_health_score = max(0.0, min(1.0, vendor.financial_health_score))
            
            # Run monitoring checks
            monthly_alerts = []
            for vendor in self.vendors:
                alerts = self.monitor.check_vendor_status(vendor)
                monthly_alerts.extend(alerts)
            
            # Triage alerts
            triaged_alerts = self.alerter.triage_alerts(monthly_alerts)
            self.alerts.extend(triaged_alerts)
            
            # Count false positives vs true positives
            for alert in triaged_alerts:
                if alert.false_positive:
                    false_positives += 1
                else:
                    true_positives += 1
        
        # Calculate metrics
        self.metrics.total_incidents_detected = incidents_detected
        self.metrics.false_positives = false_positives
        self.metrics.true_positives = true_positives
        
        if breach_detection_times:
            self.metrics.average_breach_detection_hours = sum(breach_detection_times) / len(breach_detection_times)
        
        print(f"Detected {incidents_detected} security incidents")
        print(f"Average breach detection time: {self.metrics.average_breach_detection_hours:.1f} hours")
        print(f"Generated {len(self.alerts)} alerts after triage")
        
        return {
            "incidents_detected": incidents_detected,
            "average_detection_hours": self.metrics.average_breach_detection_hours,
            "total_alerts": len(self.alerts),
            "false_positives": false_positives,
            "true_positives": true_positives
        }
    
    def calculate_risk_score_accuracy(self) -> float:
        """Calculate accuracy of risk scores compared to actual outcomes."""
        
        if not self.assessments:
            return 0.0
        
        # For each assessment, check if the risk level matched actual incidents
        correct_predictions = 0
        total_predictions = 0
        
        for assessment in self.assessments:
            vendor = next((v for v in self.vendors if v.id == assessment.vendor_id), None)
            if not vendor:
                continue
            
            # Predicted risk level
            predicted_risk = assessment.risk_level
            
            # Actual outcome (based on incidents)
            if vendor.security_incidents > 3:
                actual_risk = RiskLevel.CRITICAL
            elif vendor.security_incidents > 1:
                actual_risk = RiskLevel.HIGH
            elif vendor.security_incidents > 0:
                actual_risk = RiskLevel.MEDIUM
            else:
                actual_risk = RiskLevel.LOW
            
            # Check if prediction was within one level
            risk_levels = [RiskLevel.LOW, RiskLevel.MEDIUM, RiskLevel.HIGH, RiskLevel.CRITICAL]
            predicted_idx = risk_levels.index(predicted_risk)
            actual_idx = risk_levels.index(actual_risk)
            
            if abs(predicted_idx - actual_idx) <= 1:
                correct_predictions += 1
            
            total_predictions += 1
        
        accuracy = correct_predictions / total_predictions if total_predictions > 0 else 0.0
        self.metrics.average_risk_score_accuracy = accuracy
        
        return accuracy
    
    def calculate_business_metrics(self) -> None:
        """Calculate revenue and cost metrics."""
        
        # Revenue: $500 per vendor per year OR $10K unlimited
        # Assume mix: 70% per-vendor, 30% unlimited
        per_vendor_revenue = len(self.vendors) * 500 * 0.7
        unlimited_revenue = 10_000 * 0.3
        self.metrics.revenue_usd = per_vendor_revenue + unlimited_revenue
        
        # Costs: AI agents, infrastructure, human oversight
        # - LLM inference: $0.10 per scan, $0.50 per assessment
        # - Infrastructure: $200/month
        # - Human oversight: 10% of assessments need review ($50 each)
        
        llm_scan_cost = len(self.vendors) * 0.10
        llm_assessment_cost = self.metrics.total_assessments * 0.50
        infrastructure_cost = 200 * 12  # Annual
        human_review_cost = self.metrics.total_assessments * 0.10 * 50
        
        self.metrics.costs_usd = (
            llm_scan_cost +
            llm_assessment_cost +
            infrastructure_cost +
            human_review_cost
        )
        
        print(f"\nBusiness Metrics:")
        print(f"  Revenue: ${self.metrics.revenue_usd:,.2f}")
        print(f"  Costs: ${self.metrics.costs_usd:,.2f}")
        print(f"  Gross profit: ${self.metrics.gross_profit:,.2f}")
        print(f"  Gross margin: {self.metrics.gross_margin:.1%}")
    
    def run_simulation(self, months: int = 12) -> Dict[str, Any]:
        """
        Run complete VendorGuard simulation.
        
        Args:
            months: Number of months to simulate monitoring
        
        Returns:
            Simulation results
        """
        print("=" * 80)
        print("VENDORGUARD SIMULATION: AI-POWERED VENDOR RISK ASSESSMENT")
        print("=" * 80)
        print(f"\nInitializing vendor portfolio ({len(self.vendors)} vendors)...")
        
        # Run initial assessment cycle
        assessment_results = self.run_assessment_cycle()
        
        # Simulate monitoring period
        monitoring_results = self.simulate_monitoring_period(months=months)
        
        # Calculate accuracy
        risk_score_accuracy = self.calculate_risk_score_accuracy()
        print(f"\nRisk score accuracy: {risk_score_accuracy:.1%}")
        
        # Calculate business metrics
        self.calculate_business_metrics()
        
        # Prepare results
        results = {
            "simulation_metadata": {
                "timestamp": datetime.now().isoformat(),
                "simulation_months": months,
                "total_vendors": len(self.vendors)
            },
            "vendor_portfolio": {
                "total_vendors": len(self.vendors),
                "by_type": {},
                "average_risk_score": sum(v.risk_score for v in self.vendors) / len(self.vendors),
                "high_risk_vendors": sum(1 for v in self.vendors if v.risk_score > 0.7),
                "vendors_with_incidents": sum(1 for v in self.vendors if v.security_incidents > 0)
            },
            "assessment_results": assessment_results,
            "monitoring_results": monitoring_results,
            "risk_score_accuracy": risk_score_accuracy,
            "security_incidents": {
                "total": len(self.incidents),
                "by_severity": {},
                "by_type": {},
                "resolved": sum(1 for i in self.incidents if i.resolved)
            },
            "alerts": {
                "total": len(self.alerts),
                "false_positives": self.metrics.false_positives,
                "true_positives": self.metrics.true_positives,
                "false_positive_rate": self.metrics.false_positive_rate
            },
            "metrics": asdict(self.metrics),
            "business_metrics": {
                "revenue_usd": self.metrics.revenue_usd,
                "costs_usd": self.metrics.costs_usd,
                "gross_profit": self.metrics.gross_profit,
                "gross_margin": self.metrics.gross_margin
            }
        }
        
        # Add vendor type breakdown
        for vendor_type in VendorType:
            count = sum(1 for v in self.vendors if v.vendor_type == vendor_type)
            results["vendor_portfolio"]["by_type"][vendor_type.value] = count
        
        # Add incident breakdown
        for severity in RiskLevel:
            count = sum(1 for i in self.incidents if i.severity == severity)
            results["security_incidents"]["by_severity"][severity.value] = count
        
        for breach_type in BreachType:
            count = sum(1 for i in self.incidents if i.breach_type == breach_type)
            results["security_incidents"]["by_type"][breach_type.value] = count
        
        print("\n" + "=" * 80)
        print("SIMULATION COMPLETE")
        print("=" * 80)
        
        return results


def run_vendor_guard_simulation(months: int = 12) -> Dict[str, Any]:
    """
    Run a VendorGuard simulation.
    
    Args:
        months: Number of months to simulate
    
    Returns:
        Simulation results
    """
    sim = VendorGuardSimulation()
    return sim.run_simulation(months=months)


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Run VendorGuard simulation")
    parser.add_argument("--months", type=int, default=12, help="Months to simulate")
    
    args = parser.parse_args()
    
    results = run_vendor_guard_simulation(months=args.months)
    
    # Save results
    output_file = f"simulations/vendor_guard_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(output_file, "w") as f:
        json.dump(results, f, indent=2, default=str)
    
    print(f"\nResults saved to {output_file}")