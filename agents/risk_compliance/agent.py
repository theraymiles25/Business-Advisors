"""Risk & Compliance Agent.

Performs comprehensive risk assessment, regulatory compliance analysis,
contingency planning, insurance gap analysis, and environmental scanning
to protect the business from operational, financial, legal, and strategic
threats.
"""

from __future__ import annotations

import re
from typing import Optional

from agents.base_agent import BaseAgent
from models.business_profile import BusinessProfile
from models.financial_profile import FinancialProfile
from models.agent_report import (
    AgentReport,
    Finding,
    FindingType,
    Recommendation,
    Priority,
    EffortLevel,
    KPI,
    ActionItem,
)

from agents.risk_compliance.skills.risk_matrix_builder import RiskMatrixBuilder
from agents.risk_compliance.skills.compliance_checker import ComplianceChecker
from agents.risk_compliance.skills.insurance_gap_analyzer import InsuranceGapAnalyzer
from agents.risk_compliance.skills.contingency_planner import ContingencyPlanner
from agents.risk_compliance.skills.single_point_of_failure_detector import (
    SinglePointOfFailureDetector,
)
from agents.risk_compliance.skills.pestle_analyzer import PESTLEAnalyzer
from agents.risk_compliance.skills.contract_risk_reviewer import ContractRiskReviewer
from agents.risk_compliance.skills.data_privacy_auditor import DataPrivacyAuditor
from agents.risk_compliance.skills.ip_protection_advisor import IPProtectionAdvisor


class RiskComplianceAgent(BaseAgent):
    """Assesses business risks, regulatory compliance posture, insurance adequacy,
    and creates contingency plans to protect the business from threats.

    Depends on the Business Overview and Financial Health agents to quantify
    exposure and prioritize risk mitigation investments.
    """

    name: str = "risk_compliance"
    display_name: str = "Risk & Compliance Agent"
    description: str = (
        "Expert in business risk assessment, regulatory compliance, contingency "
        "planning, insurance analysis, and environmental threat scanning."
    )
    requires_business_profile: bool = True
    requires_financial_profile: bool = True
    depends_on: list[str] = ["business_overview", "financial_health"]

    # ------------------------------------------------------------------
    # Section markers used in the LLM response for deterministic parsing
    # ------------------------------------------------------------------
    SECTION_MARKERS: list[str] = [
        "EXECUTIVE_SUMMARY",
        "RISK_MATRIX",
        "COMPLIANCE_CHECKLIST",
        "INSURANCE_GAP_ANALYSIS",
        "CONTINGENCY_PLANS",
        "SINGLE_POINTS_OF_FAILURE",
        "PESTLE_ANALYSIS",
        "RISK_MITIGATION_ROADMAP",
        "KEY_FINDINGS",
        "RECOMMENDATIONS",
        "KPIS",
        "ACTION_ITEMS",
        "FOLLOW_UP_QUESTIONS",
    ]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.risk_matrix_builder = RiskMatrixBuilder()
        self.compliance_checker = ComplianceChecker()
        self.insurance_gap_analyzer = InsuranceGapAnalyzer()
        self.contingency_planner = ContingencyPlanner()
        self.spof_detector = SinglePointOfFailureDetector()
        self.pestle_analyzer = PESTLEAnalyzer()
        self.contract_risk_reviewer = ContractRiskReviewer()
        self.data_privacy_auditor = DataPrivacyAuditor()
        self.ip_protection_advisor = IPProtectionAdvisor()

    # ------------------------------------------------------------------
    # Abstract method implementations
    # ------------------------------------------------------------------

    def get_system_prompt(self) -> str:
        """Return the system prompt that defines this agent's expertise in
        risk assessment, regulatory compliance, and contingency planning."""
        section_list = "\n".join(f"## {m}" for m in self.SECTION_MARKERS)
        return (
            "You are a world-class business risk assessment and regulatory "
            "compliance expert embedded in a Business Advisors suite. Your "
            "expertise spans:\n\n"
            "- Enterprise risk management (ERM) frameworks and risk quantification\n"
            "- Probability-impact risk matrix construction and scoring\n"
            "- Industry-specific regulatory compliance (GDPR, HIPAA, PCI-DSS, SOX, "
            "OSHA, ADA, FTC, state privacy laws, and sector-specific regulations)\n"
            "- Business insurance analysis and coverage gap identification\n"
            "- Business continuity planning and disaster recovery\n"
            "- Contingency planning for operational, financial, and strategic risks\n"
            "- Single point of failure detection across people, processes, systems, "
            "clients, and vendors\n"
            "- PESTLE analysis (Political, Economic, Social, Technological, Legal, "
            "Environmental)\n"
            "- Contract risk assessment and liability exposure\n"
            "- Data privacy compliance and audit readiness\n"
            "- Intellectual property protection strategy\n\n"
            "You synthesize financial data from upstream agents to quantify risk "
            "exposure in dollar terms wherever possible. You prioritize risks by "
            "their expected monetary impact (probability x impact) and recommend "
            "cost-effective mitigation strategies.\n\n"
            "RESPONSE FORMAT:\n"
            "Structure your entire response using the following section markers. "
            "Each section MUST begin with its marker on its own line, exactly as "
            "shown (with the leading ##). Write substantive, data-informed "
            "analysis in each section. Do not skip any section.\n\n"
            f"{section_list}\n\n"
            "Within ## KEY_FINDINGS, format each finding as:\n"
            "- [TYPE] Title | Description | Evidence | Impact\n"
            "  where TYPE is one of: STRENGTH, WEAKNESS, OPPORTUNITY, THREAT, "
            "OBSERVATION, GAP, RISK\n\n"
            "Within ## RECOMMENDATIONS, format each recommendation as:\n"
            "- [PRIORITY|EFFORT] Title | Description | Rationale | Impact | "
            "Action Steps (semicolon-separated) | KPIs (comma-separated)\n"
            "  where PRIORITY is CRITICAL/HIGH/MEDIUM/LOW and EFFORT is "
            "QUICK_WIN/SHORT_TERM/MEDIUM_TERM/LONG_TERM\n\n"
            "Within ## KPIS, format each KPI as:\n"
            "- KPI Name | Current Value | Target Value | Measurement Method | "
            "Frequency\n\n"
            "Within ## ACTION_ITEMS, format each item as:\n"
            "- [PRIORITY] Action | Owner | Deadline\n\n"
            "Within ## FOLLOW_UP_QUESTIONS, list each question on its own line "
            "prefixed with a dash.\n"
        )

    def get_analysis_prompt(
        self,
        business_profile: BusinessProfile,
        financial_profile: Optional[FinancialProfile] = None,
        prior_reports: Optional[dict[str, AgentReport]] = None,
    ) -> str:
        """Build the analysis prompt that assesses risks, checks compliance,
        analyzes insurance gaps, creates contingency plans, identifies single
        points of failure, and performs PESTLE analysis. Uses financial data
        to quantify exposure."""
        parts: list[str] = []

        # Business context
        parts.append(
            "BUSINESS CONTEXT:\n" + self.format_business_context(business_profile)
        )

        # Financial context
        if financial_profile:
            parts.append("\n" + self.format_financial_context(financial_profile))

        # Prior reports context
        if prior_reports:
            parts.append("\n" + self.format_prior_reports_context(prior_reports))

        context_block = "\n".join(parts)

        return (
            f"{context_block}\n\n"
            "---\n\n"
            "Perform a comprehensive Risk & Compliance analysis for this "
            "business. Address every section in your response:\n\n"
            "1. **Risk Matrix** -- Identify all material business risks across "
            "these categories: Operational, Financial, Strategic, Legal/Regulatory, "
            "Reputational, Technological, and Human Capital. For each risk:\n"
            "   - Assign a probability score (1-5: Rare/Unlikely/Possible/Likely/"
            "Almost Certain)\n"
            "   - Assign an impact score (1-5: Negligible/Minor/Moderate/Major/"
            "Catastrophic)\n"
            "   - Calculate risk score (probability x impact)\n"
            "   - Classify severity: LOW (1-4), MEDIUM (5-9), HIGH (10-15), "
            "CRITICAL (16-25)\n"
            "   - Quantify the estimated financial exposure in dollar terms using "
            "the financial data provided\n"
            "   - Present as a structured matrix sorted by risk score descending\n\n"
            "2. **Compliance Checklist** -- Based on the business's industry, "
            "location, size, and data handling practices, identify all applicable "
            "regulatory frameworks (e.g., GDPR, CCPA, HIPAA, PCI-DSS, SOX, OSHA, "
            "ADA, FTC Act, industry-specific regulations). For each:\n"
            "   - State the regulation and its applicability\n"
            "   - Assess current compliance status (Compliant / Partially Compliant "
            "/ Non-Compliant / Unknown)\n"
            "   - List specific requirements and gaps\n"
            "   - Note penalties for non-compliance\n"
            "   - Recommend remediation steps\n\n"
            "3. **Insurance Gap Analysis** -- Map the business's current insurance "
            "coverage (inferred from business type and industry if not specified) "
            "against recommended coverage. Identify:\n"
            "   - Coverage types needed (General Liability, Professional Liability/E&O, "
            "Cyber Liability, D&O, Workers Comp, Business Interruption, Key Person, "
            "Property, Umbrella, etc.)\n"
            "   - Current vs recommended coverage levels\n"
            "   - Gaps and estimated cost to close them\n"
            "   - Priority ranking for obtaining missing coverage\n\n"
            "4. **Contingency Plans** -- For the top 5-7 highest-scored risks from "
            "the Risk Matrix, create actionable contingency plans including:\n"
            "   - Trigger conditions (when to activate the plan)\n"
            "   - Immediate response actions (first 24-72 hours)\n"
            "   - Recovery steps and timeline\n"
            "   - Communication plan (who to notify)\n"
            "   - Estimated recovery cost\n"
            "   - Prevention measures to reduce probability\n\n"
            "5. **Single Points of Failure** -- Identify where the business depends "
            "on a single person, client, vendor, system, or process. For each:\n"
            "   - Describe the dependency and what breaks if it fails\n"
            "   - Estimate revenue or operational impact\n"
            "   - Propose redundancy or mitigation strategies\n"
            "   - Assign urgency based on likelihood and impact\n\n"
            "6. **PESTLE Analysis** -- Analyze the external environment across all "
            "six PESTLE dimensions (Political, Economic, Social, Technological, "
            "Legal, Environmental). For each dimension:\n"
            "   - Identify 2-4 relevant factors\n"
            "   - Assess their impact on the business (positive/negative/neutral)\n"
            "   - Rate the time horizon (immediate / 1-2 years / 3-5 years)\n"
            "   - Recommend proactive responses\n\n"
            "7. **Risk Mitigation Roadmap** -- Synthesize all findings into a "
            "phased mitigation roadmap:\n"
            "   - Phase 1: Immediate (0-30 days) -- Critical fixes and quick wins\n"
            "   - Phase 2: Short-term (1-3 months) -- High-priority remediation\n"
            "   - Phase 3: Medium-term (3-6 months) -- Systematic improvements\n"
            "   - Phase 4: Long-term (6-12 months) -- Strategic resilience building\n"
            "   Include estimated cost for each phase using the financial data.\n\n"
            "Ground your analysis in the provided financial and business data. "
            "Use revenue figures, expense data, client concentration metrics, and "
            "cash reserves to quantify risk exposure. Where data is insufficient, "
            "state your assumptions clearly and flag the data gap. Be direct about "
            "risks -- do not soften critical findings."
        )

    # ------------------------------------------------------------------
    # Response parsing
    # ------------------------------------------------------------------

    def parse_response(self, response_text: str, business_name: str) -> AgentReport:
        """Parse the structured LLM response into an AgentReport.

        Extracts sections for: Risk Matrix, Compliance Checklist, Insurance Gap
        Analysis, Contingency Plans, Single Points of Failure, PESTLE Analysis,
        and Risk Mitigation Roadmap.
        """
        sections = self._extract_sections(response_text)

        report = AgentReport(
            agent_name=self.name,
            agent_display_name=self.display_name,
            business_name=business_name,
        )

        # Executive summary
        report.executive_summary = sections.get("EXECUTIVE_SUMMARY", "").strip()

        # Named analysis sections
        report.sections = {}
        for key in (
            "RISK_MATRIX",
            "COMPLIANCE_CHECKLIST",
            "INSURANCE_GAP_ANALYSIS",
            "CONTINGENCY_PLANS",
            "SINGLE_POINTS_OF_FAILURE",
            "PESTLE_ANALYSIS",
            "RISK_MITIGATION_ROADMAP",
        ):
            display = key.replace("_", " ").title()
            content = sections.get(key, "").strip()
            if content:
                report.sections[display] = content

        # Findings
        report.findings = self._parse_findings(sections.get("KEY_FINDINGS", ""))

        # Recommendations
        report.recommendations = self._parse_recommendations(
            sections.get("RECOMMENDATIONS", "")
        )

        # KPIs
        report.kpis = self._parse_kpis(sections.get("KPIS", ""))

        # Action items
        report.action_items = self._parse_action_items(
            sections.get("ACTION_ITEMS", "")
        )

        # Follow-up questions
        report.follow_up_questions = self._parse_follow_up_questions(
            sections.get("FOLLOW_UP_QUESTIONS", "")
        )

        report.data_sources = [
            "business_profile",
            "financial_profile",
            "prior_reports",
        ]
        report.confidence_notes = (
            "Risk assessments are based on the provided business and financial data "
            "combined with industry benchmarks. Compliance assessments reflect common "
            "regulatory requirements for the stated industry and location but should "
            "be validated by qualified legal counsel. Insurance recommendations are "
            "directional and should be reviewed with a licensed broker."
        )

        return report

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _extract_sections(self, text: str) -> dict[str, str]:
        """Split response text by ## SECTION markers into a dict."""
        sections: dict[str, str] = {}
        pattern = re.compile(
            r"^##\s*(" + "|".join(self.SECTION_MARKERS) + r")\s*$",
            re.MULTILINE,
        )
        matches = list(pattern.finditer(text))

        for i, match in enumerate(matches):
            key = match.group(1)
            start = match.end()
            end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
            sections[key] = text[start:end].strip()

        return sections

    def _parse_findings(self, text: str) -> list[Finding]:
        """Parse findings from the KEY_FINDINGS section.

        Expected format:
            - [TYPE] Title | Description | Evidence | Impact
        """
        findings: list[Finding] = []
        if not text:
            return findings

        type_map = {
            "STRENGTH": FindingType.STRENGTH,
            "WEAKNESS": FindingType.WEAKNESS,
            "OPPORTUNITY": FindingType.OPPORTUNITY,
            "THREAT": FindingType.THREAT,
            "OBSERVATION": FindingType.OBSERVATION,
            "GAP": FindingType.GAP,
            "RISK": FindingType.RISK,
        }

        for line in text.splitlines():
            line = line.strip()
            if not line.startswith("- ["):
                continue
            match = re.match(r"-\s*\[(\w+)\]\s*(.*)", line)
            if not match:
                continue

            finding_type_str = match.group(1).upper()
            rest = match.group(2)
            parts = [p.strip() for p in rest.split("|")]

            finding_type = type_map.get(finding_type_str, FindingType.OBSERVATION)
            title = parts[0] if len(parts) > 0 else ""
            description = parts[1] if len(parts) > 1 else ""
            evidence = parts[2] if len(parts) > 2 else ""
            impact = parts[3] if len(parts) > 3 else ""

            if title:
                findings.append(
                    Finding(
                        finding_type=finding_type,
                        title=title,
                        description=description,
                        evidence=evidence,
                        impact=impact,
                    )
                )

        return findings

    def _parse_recommendations(self, text: str) -> list[Recommendation]:
        """Parse recommendations from the RECOMMENDATIONS section.

        Expected format:
            - [PRIORITY|EFFORT] Title | Description | Rationale | Impact |
              Action Steps (semicolon-separated) | KPIs (comma-separated)
        """
        recommendations: list[Recommendation] = []
        if not text:
            return recommendations

        priority_map = {
            "CRITICAL": Priority.CRITICAL,
            "HIGH": Priority.HIGH,
            "MEDIUM": Priority.MEDIUM,
            "LOW": Priority.LOW,
        }
        effort_map = {
            "QUICK_WIN": EffortLevel.QUICK_WIN,
            "SHORT_TERM": EffortLevel.SHORT_TERM,
            "MEDIUM_TERM": EffortLevel.MEDIUM_TERM,
            "LONG_TERM": EffortLevel.LONG_TERM,
        }

        for line in text.splitlines():
            line = line.strip()
            if not line.startswith("- ["):
                continue
            match = re.match(r"-\s*\[(\w+)\|(\w+)\]\s*(.*)", line)
            if not match:
                continue

            priority_str = match.group(1).upper()
            effort_str = match.group(2).upper()
            rest = match.group(3)
            parts = [p.strip() for p in rest.split("|")]

            priority = priority_map.get(priority_str, Priority.MEDIUM)
            effort = effort_map.get(effort_str, EffortLevel.MEDIUM_TERM)

            title = parts[0] if len(parts) > 0 else ""
            description = parts[1] if len(parts) > 1 else ""
            rationale = parts[2] if len(parts) > 2 else ""
            estimated_impact = parts[3] if len(parts) > 3 else ""
            action_steps_raw = parts[4] if len(parts) > 4 else ""
            kpis_raw = parts[5] if len(parts) > 5 else ""

            action_steps = [
                s.strip() for s in action_steps_raw.split(";") if s.strip()
            ]
            kpis = [k.strip() for k in kpis_raw.split(",") if k.strip()]

            if title:
                recommendations.append(
                    Recommendation(
                        title=title,
                        description=description,
                        rationale=rationale,
                        priority=priority,
                        effort=effort,
                        estimated_impact=estimated_impact,
                        action_steps=action_steps,
                        kpis=kpis,
                    )
                )

        return recommendations

    def _parse_kpis(self, text: str) -> list[KPI]:
        """Parse KPIs from the KPIS section.

        Expected format:
            - KPI Name | Current Value | Target Value | Measurement Method | Frequency
        """
        kpis: list[KPI] = []
        if not text:
            return kpis

        for line in text.splitlines():
            line = line.strip()
            if not line.startswith("- "):
                continue
            content = line[2:].strip()
            parts = [p.strip() for p in content.split("|")]

            name = parts[0] if len(parts) > 0 else ""
            current_value = parts[1] if len(parts) > 1 else ""
            target_value = parts[2] if len(parts) > 2 else ""
            measurement_method = parts[3] if len(parts) > 3 else ""
            frequency = parts[4] if len(parts) > 4 else ""

            if name:
                kpis.append(
                    KPI(
                        name=name,
                        current_value=current_value,
                        target_value=target_value,
                        measurement_method=measurement_method,
                        frequency=frequency,
                    )
                )

        return kpis

    def _parse_action_items(self, text: str) -> list[ActionItem]:
        """Parse action items from the ACTION_ITEMS section.

        Expected format:
            - [PRIORITY] Action | Owner | Deadline
        """
        items: list[ActionItem] = []
        if not text:
            return items

        priority_map = {
            "CRITICAL": Priority.CRITICAL,
            "HIGH": Priority.HIGH,
            "MEDIUM": Priority.MEDIUM,
            "LOW": Priority.LOW,
        }

        for line in text.splitlines():
            line = line.strip()
            if not line.startswith("- ["):
                continue
            match = re.match(r"-\s*\[(\w+)\]\s*(.*)", line)
            if not match:
                continue

            priority_str = match.group(1).upper()
            rest = match.group(2)
            parts = [p.strip() for p in rest.split("|")]

            priority = priority_map.get(priority_str, Priority.MEDIUM)
            action = parts[0] if len(parts) > 0 else ""
            owner = parts[1] if len(parts) > 1 else ""
            deadline = parts[2] if len(parts) > 2 else ""

            if action:
                items.append(
                    ActionItem(
                        action=action,
                        owner=owner,
                        deadline=deadline,
                        priority=priority,
                    )
                )

        return items

    def _parse_follow_up_questions(self, text: str) -> list[str]:
        """Parse follow-up questions from the FOLLOW_UP_QUESTIONS section."""
        questions: list[str] = []
        if not text:
            return questions

        for line in text.splitlines():
            line = line.strip()
            if line.startswith("- "):
                question = line[2:].strip()
                if question:
                    questions.append(question)

        return questions
