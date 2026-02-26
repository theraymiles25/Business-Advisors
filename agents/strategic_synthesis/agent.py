"""Strategic Synthesis Agent.

The FINAL agent in the Business Advisors pipeline. Receives ALL prior agent
reports and synthesizes them into a unified, CEO-level strategic action plan.

Resolves conflicts between agent recommendations, ranks every recommendation
across domains using ICE scoring, and produces a master 30/60/90-day roadmap
along with an executive summary suitable for a single-page brief.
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

from agents.strategic_synthesis.skills.cross_agent_synthesizer import (
    CrossAgentSynthesizer,
)
from agents.strategic_synthesis.skills.conflict_resolver import ConflictResolver
from agents.strategic_synthesis.skills.priority_ranker import PriorityRanker
from agents.strategic_synthesis.skills.unified_action_plan_builder import (
    UnifiedActionPlanBuilder,
)
from agents.strategic_synthesis.skills.executive_summary_writer import (
    ExecutiveSummaryWriter,
)
from agents.strategic_synthesis.skills.kpi_dashboard_compiler import (
    KPIDashboardCompiler,
)


# Section markers the LLM must produce. The key is the marker used in the
# raw response; the value is the human-readable heading stored in the report.
_SECTION_KEYS: list[tuple[str, str]] = [
    ("EXECUTIVE_SUMMARY", "Executive Summary"),
    ("TOP_10_STRATEGIC_PRIORITIES", "Top 10 Strategic Priorities"),
    ("QUICK_WINS", "Quick Wins"),
    ("30_DAY_ACTION_PLAN", "30-Day Action Plan"),
    ("60_DAY_ACTION_PLAN", "60-Day Action Plan"),
    ("90_DAY_ACTION_PLAN", "90-Day Action Plan"),
    ("CONFLICT_RESOLUTION", "Conflict Resolution"),
    ("MASTER_KPI_DASHBOARD", "Master KPI Dashboard"),
    ("INVESTMENT_PRIORITIES", "Investment Priorities"),
    ("CRITICAL_RISKS", "Critical Risks"),
    ("LONG_TERM_STRATEGIC_VISION", "Long-Term Strategic Vision"),
]

# All 12 upstream agent names this agent depends on.
_UPSTREAM_AGENTS: list[str] = [
    "business_overview",
    "financial_health",
    "customer_intelligence",
    "competitive_analysis",
    "talent_team",
    "sop",
    "operations_efficiency",
    "product_service_development",
    "revenue_model",
    "sales_marketing",
    "scaling",
    "risk_compliance",
]


class StrategicSynthesisAgent(BaseAgent):
    """Synthesizes ALL prior agent reports into a unified strategic roadmap.

    This agent runs last (Tier 4) and has visibility into every analysis
    produced by the suite. Its purpose is to:

    1. Extract every finding and recommendation from every agent.
    2. Identify and resolve conflicts between agent recommendations.
    3. Rank all recommendations using ICE (Impact, Confidence, Ease) scoring.
    4. Build a unified 30/60/90-day action plan.
    5. Produce a CEO-level executive summary.
    6. Compile a master KPI dashboard aggregating metrics from all agents.
    """

    name: str = "strategic_synthesis"
    display_name: str = "Strategic Synthesis Agent"
    description: str = (
        "Final-stage synthesis agent that ingests all 12 prior agent reports, "
        "resolves cross-domain conflicts, ranks every recommendation, and "
        "produces a unified strategic roadmap with a master action plan."
    )
    requires_business_profile: bool = True
    requires_financial_profile: bool = True
    depends_on: list[str] = _UPSTREAM_AGENTS

    # Section markers the LLM response must contain.
    SECTION_MARKERS: list[str] = [key for key, _ in _SECTION_KEYS]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.cross_agent_synthesizer = CrossAgentSynthesizer()
        self.conflict_resolver = ConflictResolver()
        self.priority_ranker = PriorityRanker()
        self.unified_action_plan_builder = UnifiedActionPlanBuilder()
        self.executive_summary_writer = ExecutiveSummaryWriter()
        self.kpi_dashboard_compiler = KPIDashboardCompiler()

    # ------------------------------------------------------------------
    # Prompt construction
    # ------------------------------------------------------------------

    def get_system_prompt(self) -> str:
        """Return the system prompt establishing CEO-level strategic expertise."""
        section_list = "\n".join(f"  ## {m}" for m in self.SECTION_MARKERS)

        return (
            "You are an elite strategic business advisor operating at the "
            "CEO / board-advisory level. You have decades of experience "
            "synthesizing multi-domain analyses into unified, actionable "
            "business strategies for small and medium enterprises.\n\n"
            "Your core competencies:\n"
            "- Synthesizing financial, operational, market, talent, product, "
            "customer, revenue, risk, and scaling analyses into a coherent "
            "strategic narrative\n"
            "- Resolving conflicting recommendations across business domains "
            "(e.g., growth investment vs. cash conservation)\n"
            "- Prioritizing initiatives using ICE scoring (Impact 1-10, "
            "Confidence 1-10, Ease 1-10) to create a single ranked list\n"
            "- Building phased action plans that respect resource constraints "
            "and dependencies\n"
            "- Communicating complex strategy in clear, executive-ready language\n"
            "- Identifying systemic risks that span multiple business domains\n"
            "- Aligning short-term actions with long-term strategic vision\n\n"
            "Guidelines:\n"
            "1. Every recommendation must be grounded in evidence from at "
            "least one upstream agent report.\n"
            "2. When agents disagree, explain the tension explicitly, state "
            "your resolution, and justify it with financial or strategic logic.\n"
            "3. The 30/60/90-day plan must be sequenced by dependency and "
            "resource availability -- not just priority.\n"
            "4. Quantify impact wherever possible using data from the "
            "Financial Health and Revenue Model reports.\n"
            "5. The executive summary must stand alone as a one-page brief "
            "a business owner can read in under 3 minutes.\n"
            "6. Flag any critical risks that require immediate attention "
            "before strategic initiatives proceed.\n"
            "7. Use structured formatting with clear section headers for "
            "deterministic parsing.\n\n"
            "RESPONSE FORMAT:\n"
            "Structure your entire response using the following section markers. "
            "Each section MUST begin with its marker on its own line, exactly as "
            "shown (with the leading ##). Write substantive analysis in each "
            "section. Do NOT rename, reorder, or omit any section.\n\n"
            f"{section_list}\n\n"
            "After these sections, include the following structured blocks:\n\n"
            "## KEY_FINDINGS\n"
            "List synthesized findings as bullet points. Each must follow:\n"
            "- [TYPE] Title | Description | Source Agent(s) | Impact\n"
            "  TYPE: STRENGTH, WEAKNESS, OPPORTUNITY, THREAT, OBSERVATION, "
            "GAP, RISK\n\n"
            "## RECOMMENDATIONS\n"
            "List ALL prioritized recommendations. Each must follow:\n"
            "- [PRIORITY|EFFORT] Title | Description | Source Agent(s) | "
            "ICE Score (I/C/E) | Impact | "
            "Action Steps (semicolon-separated) | KPIs (comma-separated)\n"
            "  PRIORITY: CRITICAL/HIGH/MEDIUM/LOW\n"
            "  EFFORT: QUICK_WIN/SHORT_TERM/MEDIUM_TERM/LONG_TERM\n\n"
            "## KPIS\n"
            "Master KPI list with format:\n"
            "- KPI Name | Source Agent | Current Value | Target Value | "
            "Frequency\n\n"
            "## ACTION_ITEMS\n"
            "Concrete next steps:\n"
            "- [PRIORITY] Action | Owner | Deadline | Dependency\n\n"
            "## FOLLOW_UP_QUESTIONS\n"
            "List strategic questions the business owner must answer to refine "
            "the plan, each on its own line prefixed with a dash."
        )

    def get_analysis_prompt(
        self,
        business_profile: BusinessProfile,
        financial_profile: Optional[FinancialProfile] = None,
        prior_reports: Optional[dict[str, AgentReport]] = None,
    ) -> str:
        """Build the synthesis prompt incorporating all context.

        This is the most context-rich prompt in the entire suite. It includes
        the business profile, financial profile, and the full detail of all
        12 upstream agent reports.
        """
        parts: list[str] = []

        # ---- Header ----
        parts.append("# STRATEGIC SYNTHESIS REQUEST")
        parts.append("")
        parts.append(
            "You are receiving the complete output of the Business Advisors "
            "analysis suite. Twelve specialized agents have each analyzed a "
            "different domain of this business. Your task is to synthesize "
            "ALL of their findings into a single, unified strategic plan."
        )

        # ---- Business context ----
        parts.append("")
        parts.append("## BUSINESS PROFILE")
        parts.append(self.format_business_context(business_profile))

        # ---- Financial context ----
        if financial_profile:
            parts.append("")
            parts.append("## FINANCIAL PROFILE")
            parts.append(self.format_financial_context(financial_profile))

        # ---- All prior agent reports (the core input) ----
        if prior_reports:
            parts.append("")
            parts.append("## ALL AGENT REPORTS")
            parts.append(
                self._format_all_agent_reports(prior_reports)
            )

        # ---- Synthesis instructions ----
        parts.append("")
        parts.append("## SYNTHESIS INSTRUCTIONS")
        parts.append(
            "Perform a comprehensive strategic synthesis following these "
            "directives:\n\n"
            "### 1. Cross-Domain Analysis\n"
            "- Review EVERY finding and recommendation from all 12 agents.\n"
            "- Identify themes that appear across multiple agents (e.g., "
            "recurring talent gaps, consistent pricing concerns).\n"
            "- Note where multiple agents reinforce the same conclusion -- "
            "these are high-confidence priorities.\n\n"
            "### 2. Conflict Resolution\n"
            "- Identify specific contradictions between agent recommendations.\n"
            "  Examples:\n"
            "  - Scaling Agent recommends aggressive hiring but Financial "
            "Health flags tight cash reserves.\n"
            "  - Sales & Marketing wants increased ad spend but Revenue Model "
            "shows declining unit economics.\n"
            "  - Product Development recommends new features but Operations "
            "Efficiency says current delivery is strained.\n"
            "- For EACH conflict, state the tension, explain the tradeoff, "
            "and provide a clear resolution with justification.\n\n"
            "### 3. ICE Priority Ranking\n"
            "- Score EVERY recommendation from all agents using ICE:\n"
            "  - Impact (1-10): Revenue, profitability, or strategic value\n"
            "  - Confidence (1-10): How certain we are this will work, given "
            "the data quality\n"
            "  - Ease (1-10): How easy to implement given current resources\n"
            "- Rank all recommendations by composite ICE score (I x C x E) "
            "and present the Top 10.\n\n"
            "### 4. Unified Action Plan\n"
            "- Build a 30/60/90-day plan pulling the top-priority items from "
            "across all agents.\n"
            "- 30-Day Plan: Quick wins and urgent fixes. Focus on items that "
            "are low-effort / high-impact or address critical risks.\n"
            "- 60-Day Plan: Medium-term initiatives that build on the 30-day "
            "wins. Include dependency chains.\n"
            "- 90-Day Plan: Strategic investments and longer-horizon items. "
            "Tie back to the long-term vision.\n"
            "- Respect resource constraints from the Financial Health report.\n"
            "- Sequence items by dependency -- do not schedule an initiative "
            "before its prerequisites.\n\n"
            "### 5. Executive Summary\n"
            "- Write a concise overview (suitable for a single page) that a "
            "business owner can read in under 3 minutes.\n"
            "- Include: overall business health assessment, top 3-5 priorities, "
            "biggest risks, and the single most important action to take now.\n\n"
            "### 6. Master KPI Dashboard\n"
            "- Aggregate the most important KPIs from all agents into a single "
            "dashboard.\n"
            "- Include current values, targets, and measurement frequency.\n"
            "- Organize by domain (Financial, Customer, Operations, Growth, "
            "Risk).\n\n"
            "### 7. Investment Priorities\n"
            "- Given the financial constraints identified, recommend where to "
            "allocate the available growth, marketing, and hiring budgets.\n"
            "- Prioritize investments by expected ROI and strategic alignment.\n\n"
            "### 8. Critical Risks\n"
            "- Compile the most severe risks from all agents.\n"
            "- Rank by likelihood and impact.\n"
            "- Provide mitigation actions for each.\n\n"
            "### 9. Long-Term Strategic Vision\n"
            "- Based on the full analysis, articulate a 1-3 year strategic "
            "direction for the business.\n"
            "- Identify the key strategic bets and the milestones that will "
            "indicate they are paying off.\n"
            "- Describe what the business should look like in 12 months if "
            "the plan is executed well."
        )

        return "\n".join(parts)

    # ------------------------------------------------------------------
    # Response parsing
    # ------------------------------------------------------------------

    def parse_response(self, response_text: str, business_name: str) -> AgentReport:
        """Parse the structured LLM response into an AgentReport.

        Extracts the 11 named report sections, structured findings,
        recommendations, KPIs, action items, and follow-up questions.
        """
        report = AgentReport(
            agent_name=self.name,
            agent_display_name=self.display_name,
            business_name=business_name,
        )

        sections = self._extract_sections(response_text)

        # ---- Core report sections ----
        for key, display_title in _SECTION_KEYS:
            content = sections.get(key, "").strip()
            if content:
                report.sections[display_title] = content

        # ---- Executive summary (also stored at report top-level) ----
        report.executive_summary = sections.get("EXECUTIVE_SUMMARY", "").strip()

        # ---- Findings ----
        report.findings = self._parse_findings(
            sections.get("KEY_FINDINGS", "")
        )

        # ---- Recommendations ----
        report.recommendations = self._parse_recommendations(
            sections.get("RECOMMENDATIONS", "")
        )

        # ---- KPIs ----
        report.kpis = self._parse_kpis(sections.get("KPIS", ""))

        # ---- Action items ----
        report.action_items = self._parse_action_items(
            sections.get("ACTION_ITEMS", "")
        )

        # ---- Follow-up questions ----
        report.follow_up_questions = self._parse_follow_up_questions(
            sections.get("FOLLOW_UP_QUESTIONS", "")
        )

        # ---- Metadata ----
        report.data_sources = [
            "business_profile",
            "financial_profile",
        ] + [f"agent_report:{name}" for name in _UPSTREAM_AGENTS]

        report.confidence_notes = (
            "This synthesis report aggregates findings from 12 specialized "
            "agents. Confidence is highest for recommendations corroborated "
            "by multiple agents and backed by quantitative financial data. "
            "Recommendations based on inferred or estimated data from "
            "upstream agents carry lower confidence."
        )

        return report

    # ------------------------------------------------------------------
    # Expanded prior-report formatter (richer than base class version)
    # ------------------------------------------------------------------

    def _format_all_agent_reports(
        self, prior_reports: dict[str, AgentReport]
    ) -> str:
        """Format all prior agent reports with full detail for synthesis.

        Unlike the base-class ``format_prior_reports_context`` which only
        includes the executive summary and high-priority recommendations,
        this method emits every section, finding, recommendation, and KPI
        so the synthesis agent can work with the complete picture.
        """
        lines: list[str] = []

        for agent_name in _UPSTREAM_AGENTS:
            report = prior_reports.get(agent_name)
            if not report:
                lines.append(f"\n### {agent_name.replace('_', ' ').title()}")
                lines.append("[Report not available]")
                continue

            lines.append(f"\n### {report.agent_display_name}")

            # Executive summary
            if report.executive_summary:
                lines.append(f"\n**Executive Summary:**\n{report.executive_summary}")

            # All report sections
            if report.sections:
                for section_title, section_content in report.sections.items():
                    lines.append(f"\n**{section_title}:**")
                    # Truncate extremely long sections to keep within context
                    if len(section_content) > 2000:
                        lines.append(section_content[:2000] + "\n[...truncated]")
                    else:
                        lines.append(section_content)

            # Findings
            if report.findings:
                lines.append("\n**Findings:**")
                for f in report.findings:
                    evidence_part = f" (Evidence: {f.evidence})" if f.evidence else ""
                    impact_part = f" (Impact: {f.impact})" if f.impact else ""
                    lines.append(
                        f"  - [{f.finding_type.value.upper()}] {f.title}: "
                        f"{f.description}{evidence_part}{impact_part}"
                    )

            # Recommendations
            if report.recommendations:
                lines.append("\n**Recommendations:**")
                for rec in report.recommendations:
                    steps_str = "; ".join(rec.action_steps) if rec.action_steps else ""
                    kpis_str = ", ".join(rec.kpis) if rec.kpis else ""
                    lines.append(
                        f"  - [{rec.priority.value.upper()}|{rec.effort.value.upper()}] "
                        f"{rec.title}: {rec.description}"
                    )
                    if rec.estimated_impact:
                        lines.append(f"    Impact: {rec.estimated_impact}")
                    if steps_str:
                        lines.append(f"    Steps: {steps_str}")
                    if kpis_str:
                        lines.append(f"    KPIs: {kpis_str}")

            # KPIs
            if report.kpis:
                lines.append("\n**KPIs:**")
                for kpi in report.kpis:
                    lines.append(
                        f"  - {kpi.name} | Current: {kpi.current_value} | "
                        f"Target: {kpi.target_value} | Freq: {kpi.frequency}"
                    )

            lines.append("")
            lines.append("---")

        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Section extraction
    # ------------------------------------------------------------------

    def _extract_sections(self, text: str) -> dict[str, str]:
        """Split response text by ## SECTION markers into a dict.

        Recognizes both the named report sections and the structured
        data blocks (KEY_FINDINGS, RECOMMENDATIONS, etc.).
        """
        all_markers = self.SECTION_MARKERS + [
            "KEY_FINDINGS",
            "RECOMMENDATIONS",
            "KPIS",
            "ACTION_ITEMS",
            "FOLLOW_UP_QUESTIONS",
        ]
        pattern = re.compile(
            r"^##\s*(" + "|".join(re.escape(m) for m in all_markers) + r")\s*$",
            re.MULTILINE,
        )
        matches = list(pattern.finditer(text))
        sections: dict[str, str] = {}

        for i, match in enumerate(matches):
            key = match.group(1)
            start = match.end()
            end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
            sections[key] = text[start:end].strip()

        return sections

    # ------------------------------------------------------------------
    # Findings parser
    # ------------------------------------------------------------------

    @staticmethod
    def _parse_findings(text: str) -> list[Finding]:
        """Parse findings from the KEY_FINDINGS section.

        Expected format:
        - [TYPE] Title | Description | Source Agent(s) | Impact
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
            evidence = parts[2] if len(parts) > 2 else ""  # Source agent(s)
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

    # ------------------------------------------------------------------
    # Recommendations parser
    # ------------------------------------------------------------------

    @staticmethod
    def _parse_recommendations(text: str) -> list[Recommendation]:
        """Parse recommendations from the RECOMMENDATIONS section.

        Expected format:
        - [PRIORITY|EFFORT] Title | Description | Source Agent(s) |
          ICE Score (I/C/E) | Impact | Action Steps (;-sep) | KPIs (,-sep)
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
            rationale = parts[2] if len(parts) > 2 else ""  # Source agent(s)
            estimated_cost = parts[3] if len(parts) > 3 else ""  # ICE score
            estimated_impact = parts[4] if len(parts) > 4 else ""
            action_steps_raw = parts[5] if len(parts) > 5 else ""
            kpis_raw = parts[6] if len(parts) > 6 else ""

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
                        estimated_cost=estimated_cost,
                        action_steps=action_steps,
                        kpis=kpis,
                    )
                )

        return recommendations

    # ------------------------------------------------------------------
    # KPIs parser
    # ------------------------------------------------------------------

    @staticmethod
    def _parse_kpis(text: str) -> list[KPI]:
        """Parse KPIs from the KPIS section.

        Expected format:
        - KPI Name | Source Agent | Current Value | Target Value | Frequency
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
            measurement_method = parts[1] if len(parts) > 1 else ""  # Source agent
            current_value = parts[2] if len(parts) > 2 else ""
            target_value = parts[3] if len(parts) > 3 else ""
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

    # ------------------------------------------------------------------
    # Action items parser
    # ------------------------------------------------------------------

    @staticmethod
    def _parse_action_items(text: str) -> list[ActionItem]:
        """Parse action items from the ACTION_ITEMS section.

        Expected format:
        - [PRIORITY] Action | Owner | Deadline | Dependency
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
            dependencies_raw = parts[3] if len(parts) > 3 else ""
            dependencies = [
                d.strip() for d in dependencies_raw.split(";") if d.strip()
            ]

            if action:
                items.append(
                    ActionItem(
                        action=action,
                        owner=owner,
                        deadline=deadline,
                        priority=priority,
                        dependencies=dependencies,
                    )
                )

        return items

    # ------------------------------------------------------------------
    # Follow-up questions parser
    # ------------------------------------------------------------------

    @staticmethod
    def _parse_follow_up_questions(text: str) -> list[str]:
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
