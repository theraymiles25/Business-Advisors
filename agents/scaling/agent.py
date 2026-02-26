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

from agents.scaling.skills.growth_modeler import GrowthModeler
from agents.scaling.skills.capacity_planner import CapacityPlanner
from agents.scaling.skills.automation_assessor import AutomationAssessor
from agents.scaling.skills.hiring_roadmap import HiringRoadmap
from agents.scaling.skills.infrastructure_planner import InfrastructurePlanner
from agents.scaling.skills.milestone_trigger_mapper import MilestoneTriggerMapper


class ScalingAgent(BaseAgent):
    """Projects growth at 2x/5x/10x and builds a concrete scaling roadmap.

    Identifies capacity constraints, automation opportunities with ROI,
    hiring sequences, and infrastructure needs at each growth stage. Uses
    financial data from the Financial Health agent to determine what the
    business can afford and when.
    """

    name: str = "scaling"
    display_name: str = "Scaling Agent"
    description: str = (
        "Expert in business scaling strategy, growth modeling, operational "
        "capacity planning, automation ROI analysis, hiring sequencing, "
        "and infrastructure roadmapping."
    )
    requires_business_profile: bool = True
    requires_financial_profile: bool = True
    depends_on: list[str] = ["business_overview", "financial_health"]

    # ------------------------------------------------------------------
    # Section markers used in the LLM response for deterministic parsing
    # ------------------------------------------------------------------
    SECTION_MARKERS: list[str] = [
        "EXECUTIVE_SUMMARY",
        "GROWTH_MODELING",
        "CAPACITY_CONSTRAINTS",
        "AUTOMATION_OPPORTUNITIES",
        "HIRING_ROADMAP",
        "INFRASTRUCTURE_PLAN",
        "SCALING_ROADMAP_TIMELINE",
        "INVESTMENT_REQUIREMENTS",
        "KEY_FINDINGS",
        "RECOMMENDATIONS",
        "KPIS",
        "ACTION_ITEMS",
        "FOLLOW_UP_QUESTIONS",
    ]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.growth_modeler = GrowthModeler()
        self.capacity_planner = CapacityPlanner()
        self.automation_assessor = AutomationAssessor()
        self.hiring_roadmap = HiringRoadmap()
        self.infrastructure_planner = InfrastructurePlanner()
        self.milestone_trigger_mapper = MilestoneTriggerMapper()

    # ------------------------------------------------------------------
    # Prompts
    # ------------------------------------------------------------------

    def get_system_prompt(self) -> str:
        """Return the system prompt establishing this agent's expertise."""
        section_list = "\n".join(f"## {m}" for m in self.SECTION_MARKERS)
        return (
            "You are a world-class business scaling strategist embedded in a "
            "Business Advisors suite. Your expertise spans:\n\n"
            "- Growth modeling and scenario planning (2x, 5x, 10x projections)\n"
            "- Operational scaling and capacity constraint analysis\n"
            "- Infrastructure planning for technology, systems, and processes\n"
            "- Automation opportunity identification with ROI estimation\n"
            "- Hiring sequence design tied to growth triggers\n"
            "- Revenue milestone-based roadmapping\n"
            "- Capital allocation and investment prioritization for growth\n"
            "- Scaling risk identification and mitigation\n\n"
            "You synthesize financial data, operational context, and industry "
            "benchmarks to produce a concrete, stage-gated scaling plan that "
            "tells the business owner exactly what to invest in, when, and why. "
            "You ground every recommendation in the business's actual financial "
            "capacity -- never recommend spending the business cannot afford.\n\n"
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
            "Perform a comprehensive Scaling Analysis for this business. "
            "Address every section in your response:\n\n"
            "1. **Growth Modeling (2x / 5x / 10x)** -- For each growth "
            "multiplier, project the following: revenue, headcount, "
            "customer volume, operational throughput, and infrastructure "
            "requirements. Show what the business looks like at each stage "
            "in concrete numbers. Identify the critical assumptions that "
            "must hold for each scenario to be achievable. Use the current "
            "financial data as the baseline.\n\n"
            "2. **Capacity Constraints** -- Identify what breaks first at "
            "each growth stage. Analyze constraints across: people (who is "
            "overloaded?), processes (what workflows bottleneck?), technology "
            "(what systems hit limits?), finances (where does cash run "
            "short?), and management span of control. Rank constraints by "
            "severity and the growth multiple at which they become "
            "blockers.\n\n"
            "3. **Automation Opportunities** -- Audit current workflows and "
            "processes for automation potential. For each opportunity, "
            "provide: the process to automate, current manual cost (hours "
            "and dollars), recommended tool or approach, implementation "
            "cost, expected time savings, ROI calculation, and "
            "implementation priority. Focus on automations that directly "
            "remove scaling bottlenecks.\n\n"
            "4. **Hiring Roadmap** -- Sequence the roles the business needs "
            "to hire and when, tied to specific growth triggers (revenue "
            "milestones, customer volume thresholds, workload indicators). "
            "For each role specify: title, trigger for hiring, expected "
            "salary range, whether full-time/part-time/contractor, key "
            "responsibilities, and the capacity gap it fills. Prioritize "
            "revenue-generating and bottleneck-relieving hires.\n\n"
            "5. **Infrastructure Plan** -- Map the technology, tools, "
            "systems, and operational infrastructure needed at each growth "
            "stage. Cover: software platforms, communication tools, project "
            "management, CRM, financial systems, data/analytics, security, "
            "and physical infrastructure. Note what the business already "
            "has versus what needs to be added or upgraded.\n\n"
            "6. **Scaling Roadmap Timeline** -- Synthesize the above into a "
            "phased, time-bound roadmap. Define clear milestones with "
            "revenue triggers (e.g., 'At $500K ARR, hire operations "
            "manager. At $1M, implement ERP.'). Each phase should specify: "
            "revenue trigger, key hires, infrastructure changes, automation "
            "deployments, estimated investment, and expected timeline.\n\n"
            "7. **Investment Requirements** -- Summarize the total capital "
            "needed at each growth stage. Break down by category: hiring, "
            "technology, automation, infrastructure, and working capital. "
            "Cross-reference with the business's current financial capacity "
            "(cash reserves, profit margins, growth budget) to determine "
            "what is self-fundable versus what requires external capital. "
            "Flag any funding gaps.\n\n"
            "Ground your analysis in the provided financial data and prior "
            "agent findings. Where data is insufficient, state your "
            "assumptions clearly and flag the data gap. Prioritize "
            "actionable, stage-gated recommendations over theoretical "
            "frameworks."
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
            "GROWTH_MODELING",
            "CAPACITY_CONSTRAINTS",
            "AUTOMATION_OPPORTUNITIES",
            "HIRING_ROADMAP",
            "INFRASTRUCTURE_PLAN",
            "SCALING_ROADMAP_TIMELINE",
            "INVESTMENT_REQUIREMENTS",
        ):
            display = key.replace("_", " ").title()
            content = sections.get(key, "").strip()
            if content:
                report.sections[display] = content

        # Findings
        report.findings = self._parse_findings(
            sections.get("KEY_FINDINGS", "")
        )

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
            "Growth projections are scenario-based estimates. Accuracy improves "
            "with more granular financial data, historical growth rates, and "
            "operational metrics. Hiring cost estimates use industry benchmarks "
            "and should be validated against local market rates."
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

        Expected format per line:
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

        Expected format per line:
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

        Expected format per line:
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

        Expected format per line:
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
