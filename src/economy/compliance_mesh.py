"""
ComplianceMesh Simulation - AI-native SOC 2 / ISO 27001 compliance automation

Models realistic compliance certification workflows with:
- Startup customer profiles (seed to Series B, 10-200 employees)
- SOC 2 and ISO 27001 control frameworks
- AI agents for evidence collection, control mapping, gap detection
- Automated vs manual audit prep time comparison
- Cost savings vs traditional compliance consultants

Business model:
- $15K-$30K per certification (vs $50K+ traditional)
- $2K/month continuous monitoring
- Target: Seed-to-Series B SaaS companies (10-200 employees)
"""

import random
import json
import statistics
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass, asdict
from enum import Enum


class ComplianceFramework(Enum):
    SOC2_TYPE_1 = "soc2_type_1"
    SOC2_TYPE_2 = "soc2_type_2"
    ISO_27001 = "iso_27001"


class CompanyStage(Enum):
    SEED = "seed"
    SERIES_A = "series_a"
    SERIES_B = "series_b"


class ControlStatus(Enum):
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    EVIDENCE_COLLECTED = "evidence_collected"
    REMEDIATED = "remediated"
    AUDIT_READY = "audit_ready"
    PASSED = "passed"


class AgentTaskType(Enum):
    EVIDENCE_COLLECTION = "evidence_collection"
    CONTROL_MAPPING = "control_mapping"
    GAP_DETECTION = "gap_detection"
    AUDIT_PREP = "audit_prep"
    POLICY_GENERATION = "policy_generation"
    RISK_ASSESSMENT = "risk_assessment"


@dataclass
class Control:
    """Represents a single compliance control."""
    id: str
    framework: ComplianceFramework
    category: str  # security, availability, processing_integrity, etc.
    name: str
    description: str
    status: ControlStatus = ControlStatus.NOT_STARTED
    automation_percentage: float = 0.0  # 0-1, how much AI can automate
    evidence_items: Optional[List[str]] = None
    audit_hours_required: float = 0.0
    traditional_hours_required: float = 0.0
    automation_hours_saved: float = 0.0
    
    def __post_init__(self):
        if self.evidence_items is None:
            self.evidence_items = []


@dataclass
class CompanyProfile:
    """Represents a startup customer profile."""
    id: str
    name: str
    stage: CompanyStage
    employee_count: int
    annual_revenue: float
    tech_stack: List[str]
    cloud_providers: List[str]
    compliance_maturity: float  # 0-1, higher is better
    existing_controls: int
    target_framework: ComplianceFramework
    target_date: datetime


@dataclass
class AIAgent:
    """Represents an AI agent performing compliance tasks."""
    id: str
    task_type: AgentTaskType
    name: str
    efficiency: float  # 0-1, how well it performs
    tasks_completed: int = 0
    total_hours_saved: float = 0.0
    accuracy: float = 0.95


@dataclass
class SimulationMetrics:
    """Simulation performance metrics."""
    total_companies: int = 0
    total_controls: int = 0
    average_automation_percentage: float = 0.0
    average_time_to_certification_days: float = 0.0
    traditional_time_to_certification_days: float = 0.0
    total_audit_hours_saved: float = 0.0
    average_audit_hours_saved: float = 0.0
    revenue_usd: float = 0.0
    costs_usd: float = 0.0
    cost_savings_vs_traditional: float = 0.0
    
    @property
    def gross_profit(self) -> float:
        return self.revenue_usd - self.costs_usd
    
    @property
    def gross_margin(self) -> float:
        if self.revenue_usd == 0:
            return 0.0
        return self.gross_profit / self.revenue_usd


# SOC 2 and ISO 27001 control definitions
SOC2_CONTROLS = [
    {
        "category": "security",
        "name": "Access Control",
        "description": "Logical and physical access controls",
        "automation_percentage": 0.85,
        "traditional_hours": 40,
    },
    {
        "category": "security",
        "name": "Encryption",
        "description": "Data encryption at rest and in transit",
        "automation_percentage": 0.90,
        "traditional_hours": 30,
    },
    {
        "category": "security",
        "name": "Vulnerability Management",
        "description": "Regular security assessments and patches",
        "automation_percentage": 0.80,
        "traditional_hours": 35,
    },
    {
        "category": "availability",
        "name": "System Monitoring",
        "description": "Infrastructure and application monitoring",
        "automation_percentage": 0.75,
        "traditional_hours": 25,
    },
    {
        "category": "availability",
        "name": "Incident Response",
        "description": "Incident detection and response procedures",
        "automation_percentage": 0.70,
        "traditional_hours": 30,
    },
    {
        "category": "processing_integrity",
        "name": "Change Management",
        "description": "Code deployment and change approval process",
        "automation_percentage": 0.85,
        "traditional_hours": 20,
    },
    {
        "category": "processing_integrity",
        "name": "Backup and Recovery",
        "description": "Data backup and disaster recovery",
        "automation_percentage": 0.80,
        "traditional_hours": 25,
    },
    {
        "category": "confidentiality",
        "name": "Data Handling",
        "description": "Customer data classification and handling",
        "automation_percentage": 0.65,
        "traditional_hours": 45,
    },
    {
        "category": "confidentiality",
        "name": "Vendor Management",
        "description": "Third-party risk assessment",
        "automation_percentage": 0.60,
        "traditional_hours": 35,
    },
    {
        "category": "privacy",
        "name": "Data Privacy",
        "description": "GDPR/CCPA compliance and data subject rights",
        "automation_percentage": 0.70,
        "traditional_hours": 50,
    },
]

ISO_27001_CONTROLS = [
    {
        "category": "information_security_policies",
        "name": "Information Security Policies",
        "description": "Documented security policy framework",
        "automation_percentage": 0.75,
        "traditional_hours": 40,
    },
    {
        "category": "organization_of_information_security",
        "name": "Internal Organization",
        "description": "Security roles and responsibilities",
        "automation_percentage": 0.70,
        "traditional_hours": 25,
    },
    {
        "category": "human_resource_security",
        "name": "Security Awareness Training",
        "description": "Employee security training program",
        "automation_percentage": 0.80,
        "traditional_hours": 30,
    },
    {
        "category": "asset_management",
        "name": "Asset Classification",
        "description": "Information asset inventory and classification",
        "automation_percentage": 0.85,
        "traditional_hours": 35,
    },
    {
        "category": "access_control",
        "name": "Access Control Policy",
        "description": "User access management and review",
        "automation_percentage": 0.80,
        "traditional_hours": 40,
    },
    {
        "category": "cryptography",
        "name": "Encryption Policy",
        "description": "Cryptographic controls and key management",
        "automation_percentage": 0.85,
        "traditional_hours": 30,
    },
    {
        "category": "physical_security",
        "name": "Physical Security",
        "description": "Data center and office security",
        "automation_percentage": 0.60,
        "traditional_hours": 45,
    },
    {
        "category": "operations_security",
        "name": "Operations Security",
        "description": "Change, capacity, and malware management",
        "automation_percentage": 0.75,
        "traditional_hours": 35,
    },
    {
        "category": "communications_security",
        "name": "Network Security",
        "description": "Network controls and segmentation",
        "automation_percentage": 0.80,
        "traditional_hours": 40,
    },
    {
        "category": "system_development_maintenance",
        "name": "Secure Development",
        "description": "SDLC security and code review",
        "automation_percentage": 0.75,
        "traditional_hours": 50,
    },
    {
        "category": "supplier_relationships",
        "name": "Supplier Security",
        "description": "Third-party security assessment",
        "automation_percentage": 0.65,
        "traditional_hours": 30,
    },
    {
        "category": "incident_management",
        "name": "Incident Management",
        "description": "Security incident response and reporting",
        "automation_percentage": 0.70,
        "traditional_hours": 35,
    },
    {
        "category": "business_continuity",
        "name": "Business Continuity",
        "description": "BCP and disaster recovery planning",
        "automation_percentage": 0.65,
        "traditional_hours": 40,
    },
    {
        "category": "compliance",
        "name": "Compliance Requirements",
        "description": "Legal and contractual compliance",
        "automation_percentage": 0.60,
        "traditional_hours": 30,
    },
]


class ComplianceMeshSimulation:
    """
    Simulates AI-native compliance automation for SaaS startups.
    
    Models:
    - Company onboarding and assessment
    - AI agent task orchestration
    - Evidence collection and control mapping
    - Gap detection and remediation
    - Audit preparation and certification
    """
    
    def __init__(self, num_companies: int = 50):
        self.num_companies = num_companies
        self.companies: List[CompanyProfile] = []
        self.controls: List[Control] = []
        self.agents: List[AIAgent] = []
        self.metrics = SimulationMetrics()
        
        # Initialize simulation
        self._initialize_agents()
        self._initialize_companies()
        self._initialize_controls()
    
    def _initialize_agents(self):
        """Create AI agents for different compliance tasks."""
        agent_templates = [
            (AgentTaskType.EVIDENCE_COLLECTION, "Evidence Collector", 0.92),
            (AgentTaskType.CONTROL_MAPPING, "Control Mapper", 0.88),
            (AgentTaskType.GAP_DETECTION, "Gap Analyzer", 0.90),
            (AgentTaskType.AUDIT_PREP, "Audit Prep Specialist", 0.85),
            (AgentTaskType.POLICY_GENERATION, "Policy Generator", 0.93),
            (AgentTaskType.RISK_ASSESSMENT, "Risk Assessor", 0.87),
        ]
        
        for i, (task_type, name, efficiency) in enumerate(agent_templates):
            agent = AIAgent(
                id=f"agent_{i+1}",
                task_type=task_type,
                name=name,
                efficiency=efficiency,
                accuracy=random.uniform(0.90, 0.98),
            )
            self.agents.append(agent)
    
    def _initialize_companies(self):
        """Generate realistic startup customer profiles."""
        tech_stacks = [
            ["Python", "React", "PostgreSQL", "AWS", "Docker"],
            ["Node.js", "Vue", "MongoDB", "GCP", "Kubernetes"],
            ["Java", "Angular", "MySQL", "Azure", "Terraform"],
            ["Go", "React", "PostgreSQL", "AWS", "Kubernetes"],
            ["Ruby", "React", "Redis", "DigitalOcean"],
        ]
        
        cloud_providers = ["AWS", "GCP", "Azure", "DigitalOcean", "Hetzner"]
        
        for i in range(self.num_companies):
            # Company stage distribution (more seed/series A)
            stage_probs = [0.4, 0.4, 0.2]  # seed, series_a, series_b
            stage = random.choices(
                [CompanyStage.SEED, CompanyStage.SERIES_A, CompanyStage.SERIES_B],
                weights=stage_probs
            )[0]
            
            # Employee count based on stage
            if stage == CompanyStage.SEED:
                employee_count = random.randint(10, 30)
                annual_revenue = random.uniform(500_000, 2_000_000)
            elif stage == CompanyStage.SERIES_A:
                employee_count = random.randint(25, 75)
                annual_revenue = random.uniform(2_000_000, 10_000_000)
            else:  # SERIES_B
                employee_count = random.randint(60, 200)
                annual_revenue = random.uniform(8_000_000, 30_000_000)
            
            # Tech stack
            tech_stack = random.choice(tech_stacks)
            cloud_provider = random.choice(cloud_providers)
            
            # Compliance maturity (seed companies typically lower)
            if stage == CompanyStage.SEED:
                compliance_maturity = random.uniform(0.1, 0.3)
            elif stage == CompanyStage.SERIES_A:
                compliance_maturity = random.uniform(0.2, 0.5)
            else:
                compliance_maturity = random.uniform(0.4, 0.7)
            
            # Target framework
            framework = random.choice([
                ComplianceFramework.SOC2_TYPE_1,
                ComplianceFramework.SOC2_TYPE_2,
                ComplianceFramework.ISO_27001,
            ])
            
            # Target date (6-12 months from now)
            months_ahead = random.randint(6, 12)
            target_date = datetime.now() + timedelta(days=30 * months_ahead)
            
            company = CompanyProfile(
                id=f"company_{i+1}",
                name=f"SaaS Startup {i+1}",
                stage=stage,
                employee_count=employee_count,
                annual_revenue=annual_revenue,
                tech_stack=tech_stack,
                cloud_providers=[cloud_provider],
                compliance_maturity=compliance_maturity,
                existing_controls=random.randint(0, 5),
                target_framework=framework,
                target_date=target_date,
            )
            self.companies.append(company)
    
    def _initialize_controls(self):
        """Initialize control framework definitions."""
        # SOC 2 controls
        for i, ctrl_def in enumerate(SOC2_CONTROLS):
            control = Control(
                id=f"soc2_{i+1}",
                framework=ComplianceFramework.SOC2_TYPE_1,
                category=ctrl_def["category"],
                name=ctrl_def["name"],
                description=ctrl_def["description"],
                automation_percentage=ctrl_def["automation_percentage"],
                traditional_hours_required=ctrl_def["traditional_hours"],
                audit_hours_required=ctrl_def["traditional_hours"] * (1 - ctrl_def["automation_percentage"]),
            )
            self.controls.append(control)
        
        # ISO 27001 controls
        for i, ctrl_def in enumerate(ISO_27001_CONTROLS):
            control = Control(
                id=f"iso_{i+1}",
                framework=ComplianceFramework.ISO_27001,
                category=ctrl_def["category"],
                name=ctrl_def["name"],
                description=ctrl_def["description"],
                automation_percentage=ctrl_def["automation_percentage"],
                traditional_hours_required=ctrl_def["traditional_hours"],
                audit_hours_required=ctrl_def["traditional_hours"] * (1 - ctrl_def["automation_percentage"]),
            )
            self.controls.append(control)
    
    def simulate_certification_process(self) -> Dict[str, Any]:
        """
        Simulate the full certification process for all companies.
        
        Returns:
            Simulation results with metrics
        """
        total_traditional_hours = 0.0
        total_automated_hours = 0.0
        total_hours_saved = 0.0
        certification_durations = []
        traditional_durations = []
        
        for company in self.companies:
            # Get controls for this company's target framework
            framework_controls = [
                c for c in self.controls
                if c.framework == company.target_framework
            ]
            
            # Simulate control implementation
            company_traditional_hours = 0.0
            company_automated_hours = 0.0
            
            for control in framework_controls:
                # Calculate hours based on automation
                traditional_hours = control.traditional_hours_required
                automated_hours = control.audit_hours_required
                
                # Adjust based on company's compliance maturity
                maturity_factor = 1.0 + (1.0 - company.compliance_maturity) * 0.5
                traditional_hours *= maturity_factor
                automated_hours *= maturity_factor
                
                company_traditional_hours += traditional_hours
                company_automated_hours += automated_hours
                
                # Update control status (simplified)
                control.status = ControlStatus.PASSED
                control.automation_hours_saved = traditional_hours - automated_hours
            
            # Simulate AI agents working on this company
            for agent in self.agents:
                agent.tasks_completed += len(framework_controls)
                hours_saved = (company_traditional_hours - company_automated_hours) * agent.efficiency * 0.3
                agent.total_hours_saved += hours_saved
            
            total_traditional_hours += company_traditional_hours
            total_automated_hours += company_automated_hours
            total_hours_saved += company_traditional_hours - company_automated_hours
            
            # Certification duration (traditional: 6-12 months, automated: 3-6 months)
            traditional_days = random.randint(180, 360)
            automated_days = int(traditional_days * random.uniform(0.4, 0.6))
            
            traditional_durations.append(traditional_days)
            certification_durations.append(automated_days)
        
        # Calculate metrics
        self.metrics.total_companies = len(self.companies)
        self.metrics.total_controls = len(self.controls)
        
        avg_automation = statistics.mean([
            c.automation_percentage for c in self.controls
        ])
        self.metrics.average_automation_percentage = avg_automation
        
        self.metrics.average_time_to_certification_days = statistics.mean(certification_durations)
        self.metrics.traditional_time_to_certification_days = statistics.mean(traditional_durations)
        
        self.metrics.total_audit_hours_saved = total_hours_saved
        self.metrics.average_audit_hours_saved = total_hours_saved / len(self.companies)
        
        # Revenue model
        # SOC 2 Type 1: $15K, SOC 2 Type 2: $25K, ISO 27001: $30K
        pricing = {
            ComplianceFramework.SOC2_TYPE_1: 15_000,
            ComplianceFramework.SOC2_TYPE_2: 25_000,
            ComplianceFramework.ISO_27001: 30_000,
        }
        
        revenue = sum(
            pricing[company.target_framework]
            for company in self.companies
        )
        
        # Costs (AI agents, human oversight, infrastructure)
        # Assume 20% of revenue goes to costs
        costs = revenue * 0.20
        
        self.metrics.revenue_usd = revenue
        self.metrics.costs_usd = costs
        
        # Cost savings vs traditional ($50K per certification)
        traditional_cost = len(self.companies) * 50_000
        self.metrics.cost_savings_vs_traditional = traditional_cost - revenue
        
        return {
            "total_companies": self.metrics.total_companies,
            "total_controls": self.metrics.total_controls,
            "average_automation_percentage": self.metrics.average_automation_percentage,
            "average_time_to_certification_days": self.metrics.average_time_to_certification_days,
            "traditional_time_to_certification_days": self.metrics.traditional_time_to_certification_days,
            "total_audit_hours_saved": self.metrics.total_audit_hours_saved,
            "average_audit_hours_saved": self.metrics.average_audit_hours_saved,
            "revenue_usd": self.metrics.revenue_usd,
            "costs_usd": self.metrics.costs_usd,
            "cost_savings_vs_traditional": self.metrics.cost_savings_vs_traditional,
            "certification_durations": certification_durations,
            "traditional_durations": traditional_durations,
        }


def run_compliance_mesh_simulation(
    num_companies: int = 50
) -> Dict[str, Any]:
    """
    Run a ComplianceMesh simulation.
    
    Args:
        num_companies: Number of companies to simulate
    
    Returns:
        Simulation results
    """
    print(f"Starting ComplianceMesh simulation ({num_companies} companies)...")
    print("-" * 60)
    
    # Initialize simulation
    sim = ComplianceMeshSimulation(num_companies=num_companies)
    print(f"Initialized {len(sim.agents)} AI agents")
    print(f"Initialized {len(sim.controls)} compliance controls")
    
    # Run simulation
    results = sim.simulate_certification_process()
    
    print(f"\nSimulation Complete:")
    print(f"  Total companies: {results['total_companies']}")
    print(f"  Total controls: {results['total_controls']}")
    
    print(f"\nAutomation Metrics:")
    print(f"  Average automation: {results['average_automation_percentage']:.1%}")
    print(f"  Avg time to certification: {results['average_time_to_certification_days']:.0f} days")
    print(f"  Traditional time to certification: {results['traditional_time_to_certification_days']:.0f} days")
    print(f"  Time reduction: {(1 - results['average_time_to_certification_days'] / results['traditional_time_to_certification_days']):.1%}")
    
    print(f"\nAudit Prep Efficiency:")
    print(f"  Total hours saved: {results['total_audit_hours_saved']:.0f}")
    print(f"  Avg hours saved per company: {results['average_audit_hours_saved']:.0f}")
    
    print(f"\nBusiness Metrics:")
    print(f"  Revenue: ${results['revenue_usd']:,.2f}")
    print(f"  Costs: ${results['costs_usd']:,.2f}")
    print(f"  Cost savings vs traditional: ${results['cost_savings_vs_traditional']:,.2f}")
    
    gross_profit = results['revenue_usd'] - results['costs_usd']
    gross_margin = gross_profit / results['revenue_usd'] if results['revenue_usd'] > 0 else 0
    
    print(f"  Gross profit: ${gross_profit:,.2f}")
    print(f"  Gross margin: {gross_margin:.1%}")
    
    return results


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Run ComplianceMesh simulation")
    parser.add_argument("--companies", type=int, default=50, help="Number of companies to simulate")
    
    args = parser.parse_args()
    
    results = run_compliance_mesh_simulation(num_companies=args.companies)
    
    # Save results
    output_file = f"simulations/compliance_mesh_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(output_file, "w") as f:
        json.dump(results, f, indent=2, default=str)
    
    print(f"\nResults saved to {output_file}")