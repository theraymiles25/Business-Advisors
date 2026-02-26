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


class CustomerIntelligenceAgent(BaseAgent):
    """Analyzes customer segments, lifetime value, churn risk, and satisfaction
    drivers to build a comprehensive customer intelligence profile."""

    name: str = "customer_intelligence"
    display_name: str = "Customer Intelligence Agent"
    description: str = (
        "Expert in customer analytics, segmentation, lifetime value modeling, "
        "churn analysis, and satisfaction driver identification."
    )
    requires_business_profile: bool = True
    requires_financial_profile: bool = True
    depends_on: list[str] = ["business_overview", "financial_health"]

    # ------------------------------------------------------------------
    # Section markers used in the LLM response for deterministic parsing
    # ------------------------------------------------------------------
    SECTION_MARKERS: list[str] = [
        "EXECUTIVE_SUMMARY",
        "CUSTOMER_SEGMENTATION",
        "LIFETIME_VALUE_ANALYSIS",
        "CHURN_ANALYSIS",
        "IDEAL_CUSTOMER_PROFILE",
        "SATISFACTION_DRIVERS",
        "ACQUISITION_COST_ANALYSIS",
        "KEY_FINDINGS",
        "RECOMMENDATIONS",
        "KPIS",
        "ACTION_ITEMS",
        "FOLLOW_UP_QUESTIONS",
    ]

    # ------------------------------------------------------------------
    # Prompts
    # ------------------------------------------------------------------

    def get_system_prompt(self) -> str:
        """Return the system prompt that establishes this agent's expertise."""
        section_list = "\n".join(f"## {m}" for m in self.SECTION_MARKERS)
        return (
            "You are a world-class customer intelligence analyst embedded in a "
            "Business Advisors suite. Your expertise spans customer analytics, "
            "behavioral segmentation, lifetime value modeling, churn prediction, "
            "ideal customer profiling, satisfaction measurement, and customer "
            "acquisition cost optimization.\n\n"
            "You synthesize quantitative financial data with qualitative business "
            "context to produce actionable customer intelligence that directly "
            "impacts revenue growth, retention, and profitability.\n\n"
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
        """Build the analysis prompt incorporating all available context."""
        parts: list[str] = []

        # Business context
        parts.append("BUSINESS CONTEXT:\n" + self.format_business_context(business_profile))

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
            "Perform a comprehensive Customer Intelligence analysis for this "
            "business. Address every section in your response:\n\n"
            "1. **Customer Segmentation** -- Identify and characterize distinct "
            "customer segments based on revenue contribution, purchasing behavior, "
            "industry vertical, engagement level, and lifecycle stage. Estimate "
            "the size and growth trajectory of each segment.\n\n"
            "2. **Lifetime Value Analysis** -- Model customer lifetime value for "
            "each identified segment. Factor in average revenue per customer, "
            "purchase frequency, retention rates, and margin contributions. "
            "Highlight the highest-LTV segments and explain why they are "
            "most valuable.\n\n"
            "3. **Churn Analysis** -- Identify leading indicators of customer "
            "churn, at-risk behavioral patterns, and segments with the highest "
            "churn probability. Quantify the revenue impact of churn where "
            "possible. Propose early-warning triggers.\n\n"
            "4. **Ideal Customer Profile** -- Synthesize the highest-value, "
            "lowest-churn segments into a detailed Ideal Customer Profile (ICP). "
            "Include firmographic, behavioral, and needs-based criteria. Explain "
            "how the ICP should inform marketing, sales, and product decisions.\n\n"
            "5. **Satisfaction Drivers** -- Identify the primary factors that "
            "drive customer satisfaction, loyalty, and referral behavior. "
            "Distinguish between hygiene factors (must-haves) and delight "
            "factors (differentiators). Link drivers to retention and LTV.\n\n"
            "6. **Acquisition Cost Analysis** -- Analyze customer acquisition "
            "cost (CAC) across segments and channels. Calculate LTV:CAC ratios "
            "where data allows. Identify the most capital-efficient acquisition "
            "paths and recommend budget reallocation opportunities.\n\n"
            "Ground your analysis in the provided data. Where data is "
            "insufficient, state your assumptions clearly and flag the data "
            "gap. Prioritize actionable insights over theoretical frameworks."
        )

    # ------------------------------------------------------------------
    # Response parsing
    # ------------------------------------------------------------------

    def parse_response(self, response_text: str, business_name: str) -> AgentReport:
        """Parse the structured LLM response into an AgentReport."""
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
            "CUSTOMER_SEGMENTATION",
            "LIFETIME_VALUE_ANALYSIS",
            "CHURN_ANALYSIS",
            "IDEAL_CUSTOMER_PROFILE",
            "SATISFACTION_DRIVERS",
            "ACQUISITION_COST_ANALYSIS",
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

        report.data_sources = ["business_profile", "financial_profile", "prior_reports"]

        return report

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _extract_sections(self, text: str) -> dict[str, str]:
        """Split response text by ## SECTION markers into a dict."""
        sections: dict[str, str] = {}
        pattern = re.compile(r"^##\s*(" + "|".join(self.SECTION_MARKERS) + r")\s*$", re.MULTILINE)
        matches = list(pattern.finditer(text))

        for i, match in enumerate(matches):
            key = match.group(1)
            start = match.end()
            end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
            sections[key] = text[start:end].strip()

        return sections

    def _parse_findings(self, text: str) -> list[Finding]:
        """Parse findings from the KEY_FINDINGS section."""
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
            match = re.match(
                r"-\s*\[(\w+)\]\s*(.*)",
                line,
            )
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
        """Parse recommendations from the RECOMMENDATIONS section."""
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
            match = re.match(
                r"-\s*\[(\w+)\|(\w+)\]\s*(.*)",
                line,
            )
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

            action_steps = [s.strip() for s in action_steps_raw.split(";") if s.strip()]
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
        """Parse KPIs from the KPIS section."""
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
        """Parse action items from the ACTION_ITEMS section."""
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
