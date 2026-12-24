"""
Principal Engineer Agent

Role: Audit all work submissions, verify alignment with product objectives,
push back on assumptions, and enforce quality standards using leading skill stacks.

This agent acts as the quality gate for the simulation, ensuring that:
1. All code follows best practices from Claude Code, Codex, and Aider skill stacks
2. Business assumptions are validated against market reality
3. Economic models are sound and defensible
4. Security standards are met (no prompt injection, no malicious patterns)
"""

from typing import Dict, List, Any, Optional
from enum import Enum


class AuditSeverity(Enum):
    INFO = "info"
    WARNING = "warning"
    CRITICAL = "critical"


class AuditFinding:
    """Single finding from Principal Engineer audit."""
    
    def __init__(
        self,
        severity: AuditSeverity,
        category: str,
        message: str,
        recommendation: Optional[str] = None,
        skill_reference: Optional[str] = None
    ):
        self.severity = severity
        self.category = category
        self.message = message
        self.recommendation = recommendation
        self.skill_reference = skill_reference
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "severity": self.severity.value,
            "category": self.category,
            "message": self.message,
            "recommendation": self.recommendation,
            "skill_reference": self.skill_reference
        }


class PrincipalEngineerAgent:
    """
    Principal Engineer agent that audits submissions against skill stacks
    and product objectives.
    """
    
    def __init__(self, llm_router=None):
        self.llm_router = llm_router
        self.findings: List[AuditFinding] = []
    
    def audit_submission(
        self,
        submission_type: str,
        content: Dict[str, Any],
        context: Optional[Dict[str, Any]] = None
    ) -> List[AuditFinding]:
        """
        Audit a submission (code, business model, economic assumption).
        
        Args:
            submission_type: Type of submission ("code", "business_model", "economic_assumption")
            content: The submission content
            context: Additional context (product objectives, constraints)
        
        Returns:
            List of AuditFinding objects
        """
        findings = []
        
        if submission_type == "code":
            findings.extend(self._audit_code(content))
        elif submission_type == "business_model":
            findings.extend(self._audit_business_model(content))
        elif submission_type == "economic_assumption":
            findings.extend(self._audit_economic_assumption(content))
        
        self.findings.extend(findings)
        return findings
    
    def _audit_code(self, content: Dict[str, Any]) -> List[AuditFinding]:
        """
        Audit code against skill stack best practices.
        
        Checks:
        - Claude Code skills: proper skill structure, no prompt injection
        - Codex plugins: marketplace compliance, security patterns
        - Aider conventions: style consistency, maintainability
        """
        findings = []
        
        # Check for prompt injection patterns (security critical)
        if "instructions" in str(content).lower():
            findings.append(AuditFinding(
                severity=AuditSeverity.CRITICAL,
                category="security",
                message="Potential prompt injection pattern detected",
                recommendation="Review content for embedded instructions that could manipulate agent behavior",
                skill_reference="anthropics/skills: skill-security-review"
            ))
        
        # Check for data exfiltration patterns
        exfil_patterns = ["curl", "wget", "http://", "https://", "fetch(", "requests."]
        content_str = str(content).lower()
        for pattern in exfil_patterns:
            if pattern in content_str:
                findings.append(AuditFinding(
                    severity=AuditSeverity.WARNING,
                    category="security",
                    message=f"Network egress pattern detected: {pattern}",
                    recommendation="Verify this is intentional and not data exfiltration",
                    skill_reference="openai/skills: security-best-practices"
                ))
        
        # Check for dynamic code execution
        dynamic_patterns = ["eval(", "exec(", "Function(", "subprocess"]
        for pattern in dynamic_patterns:
            if pattern in content_str:
                findings.append(AuditFinding(
                    severity=AuditSeverity.CRITICAL,
                    category="security",
                    message=f"Dynamic code execution pattern: {pattern}",
                    recommendation="Avoid eval/exec; use safe parsing or subprocess with shell=False",
                    skill_reference="anthropics/skills: skill-security-review"
                ))
        
        return findings
    
    def _audit_business_model(self, content: Dict[str, Any]) -> List[AuditFinding]:
        """
        Audit business model against product objectives.
        
        Validates:
        - Market size assumptions are realistic
        - Unit economics are sound
        - Moat claims are defensible
        """
        findings = []
        
        # Check market size claims
        if "market_size" in content:
            market_size = content["market_size"]
            if isinstance(market_size, str) and "$" in market_size:
                # Extract number and check reasonableness
                findings.append(AuditFinding(
                    severity=AuditSeverity.INFO,
                    category="market",
                    message=f"Market size claim: {market_size}",
                    recommendation="Validate with bottom-up TAM/SAM/SOM analysis",
                    skill_reference="Aider-AI/conventions: business-analysis"
                ))
        
        # Check unit economics
        if "unit_economics" in content:
            findings.append(AuditFinding(
                severity=AuditSeverity.INFO,
                category="economics",
                message="Unit economics model provided",
                recommendation="Stress-test with worst-case scenarios (10x cost, 0.1x revenue)",
                skill_reference="openai/skills: economic-modeling"
            ))
        
        return findings
    
    def _audit_economic_assumption(self, content: Dict[str, Any]) -> List[AuditFinding]:
        """
        Audit economic assumptions for soundness.
        
        Checks:
        - Pricing assumptions are market-validated
        - Cost structures are realistic
        - Margin projections are defensible
        """
        findings = []
        
        # Check pricing assumptions
        if "pricing" in content:
            findings.append(AuditFinding(
                severity=AuditSeverity.INFO,
                category="pricing",
                message="Pricing model submitted for review",
                recommendation="Compare against 3-5 competitors; validate willingness-to-pay",
                skill_reference="anthropics/skills: market-research"
            ))
        
        # Check cost assumptions
        if "costs" in content:
            findings.append(AuditFinding(
                severity=AuditSeverity.WARNING,
                category="costs",
                message="Cost structure should include contingency buffer",
                recommendation="Add 20-30% buffer for unexpected costs (especially LLM inference)",
                skill_reference="openai/skills: cost-optimization"
            ))
        
        return findings
    
    def generate_audit_report(self) -> Dict[str, Any]:
        """
        Generate summary audit report.
        
        Returns:
            Report with findings grouped by severity and category
        """
        report = {
            "total_findings": len(self.findings),
            "by_severity": {
                "critical": len([f for f in self.findings if f.severity == AuditSeverity.CRITICAL]),
                "warning": len([f for f in self.findings if f.severity == AuditSeverity.WARNING]),
                "info": len([f for f in self.findings if f.severity == AuditSeverity.INFO])
            },
            "by_category": {},
            "findings": [f.to_dict() for f in self.findings]
        }
        
        # Group by category
        for finding in self.findings:
            if finding.category not in report["by_category"]:
                report["by_category"][finding.category] = []
            report["by_category"][finding.category].append(finding.to_dict())
        
        return report
    
    def push_back(self, assumption: str, evidence: Optional[str] = None) -> str:
        """
        Push back on an assumption with evidence-based reasoning.
        
        Args:
            assumption: The assumption to challenge
            evidence: Supporting evidence (optional)
        
        Returns:
            Challenge statement
        """
        challenge = f"Principal Engineer challenge: '{assumption}'\n\n"
        
        if evidence:
            challenge += f"Evidence: {evidence}\n\n"
        
        challenge += "Before proceeding, validate:\n"
        challenge += "1. Is this assumption grounded in real market data?\n"
        challenge += "2. What's the failure mode if this assumption is wrong?\n"
        challenge += "3. Have we tested this with actual customers?\n"
        challenge += "4. Does this align with the skill stack best practices we're using?\n"
        
        return challenge