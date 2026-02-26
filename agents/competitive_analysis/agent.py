"""Competitive Analysis Agent.

Analyzes the competitive landscape surrounding a client's business, profiling
known and inferred competitors, mapping feature parity, benchmarking pricing,
identifying market gaps, and recommending differentiation strategies.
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

_SECTION_KEYS: list[tuple[str, str]] = [
    ("COMPETITIVE_LANDSCAPE", "Competitive Landscape"),
    ("COMPETITOR_PROFILES", "Competitor Profiles"),
    ("FEATURE_COMPARISON_MATRIX", "Feature Comparison Matrix"),
    ("PRICING_BENCHMARK", "Pricing Benchmark"),
    ("MARKET_GAPS", "Market Gaps"),
    ("DIFFERENTIATION_STRATEGY", "Differentiation Strategy"),
    ("COMPETITIVE_SWOT", "Competitive SWOT"),
]


class CompetitiveAnalysisAgent(BaseAgent):
    """Agent that evaluates the competitive landscape and positioning."""

    name: str = "competitive_analysis"
    display_name: str = "Competitive Analysis Agent"
    description: str = (
        "Evaluates the competitive landscape including competitor profiling, "
        "feature comparison, pricing benchmarking, market gap identification, "
        "and differentiation strategy."
    )
    requires_business_profile: bool = True
    requires_financial_profile: bool = True
    depends_on: list[str] = ["business_overview", "financial_health"]

    # ------------------------------------------------------------------
    # Prompt construction
    # ------------------------------------------------------------------

    def get_system_prompt(self) -> str:
        """Return the system prompt establishing the agent's expertise."""
        return (
            "You are a senior competitive-intelligence analyst with deep "
            "expertise in market positioning, competitive strategy, and "
            "differentiation for small-to-mid-size businesses.\n\n"
            "Your competencies include:\n"
            "- Identifying and profiling direct, indirect, and emerging competitors\n"
            "- Building feature-comparison matrices across product and service offerings\n"
            "- Benchmarking pricing models and tiers against the competitive set\n"
            "- Spotting underserved market segments, unmet customer needs, and white-space opportunities\n"
            "- Crafting actionable differentiation strategies rooted in evidence\n"
            "- Conducting competitive SWOT analysis tied to measurable business impact\n\n"
            "Guidelines:\n"
            "1. Be specific and evidence-based. Reference concrete competitor names, "
            "features, and price points whenever possible.\n"
            "2. Distinguish between known facts (from the provided profile) and "
            "inferences you draw from industry knowledge. Label inferences clearly.\n"
            "3. Prioritize actionable recommendations over descriptive observations.\n"
            "4. Where exact data is unavailable, provide directional estimates and "
            "explain your reasoning.\n"
            "5. Use structured formatting with clear section headers so findings "
            "can be parsed programmatically.\n"
            "6. Consider both online and offline competitive dynamics.\n"
            "7. Assess competitive threats on a 1-3 year horizon, not just today."
        )

    def get_analysis_prompt(
        self,
        business_profile: BusinessProfile,
        financial_profile: Optional[FinancialProfile] = None,
        prior_reports: Optional[dict[str, AgentReport]] = None,
    ) -> str:
        """Build the full analysis prompt with all available context."""
        parts: list[str] = []

        # --- Business context ---
        parts.append("=== BUSINESS PROFILE ===")
        parts.append(self.format_business_context(business_profile))

        # --- Financial context ---
        if financial_profile:
            parts.append("\n=== FINANCIAL PROFILE ===")
            parts.append(self.format_financial_context(financial_profile))

        # --- Prior agent reports ---
        if prior_reports:
            parts.append("\n=== PRIOR AGENT FINDINGS ===")
            parts.append(self.format_prior_reports_context(prior_reports))

        # --- Known competitors shortcut ---
        if business_profile.competitors:
            parts.append("\n=== KNOWN COMPETITORS ===")
            for comp in business_profile.competitors:
                lines = [f"- {comp.name}"]
                if comp.description:
                    lines.append(f"  Description: {comp.description}")
                if comp.strengths:
                    lines.append(f"  Strengths: {', '.join(comp.strengths)}")
                if comp.weaknesses:
                    lines.append(f"  Weaknesses: {', '.join(comp.weaknesses)}")
                if comp.estimated_market_share:
                    lines.append(f"  Est. Market Share: {comp.estimated_market_share}")
                if comp.pricing_comparison:
                    lines.append(f"  Pricing vs. Client: {comp.pricing_comparison}")
                parts.append("\n".join(lines))

        # --- Analysis instructions ---
        parts.append(
            "\n=== ANALYSIS REQUEST ===\n"
            "Produce a comprehensive competitive analysis for this business. "
            "Cover each section below and use the exact section markers shown.\n\n"
            "## COMPETITIVE_LANDSCAPE\n"
            "Provide a narrative overview of the competitive environment:\n"
            "- Market structure (fragmented, consolidated, oligopoly, etc.)\n"
            "- Key competitive dynamics and recent shifts\n"
            "- Barriers to entry and switching costs\n"
            "- Technology or regulatory trends reshaping competition\n\n"
            "## COMPETITOR_PROFILES\n"
            "For each major competitor (at least 3-5), provide:\n"
            "- Company overview and positioning statement\n"
            "- Core offerings and target segments\n"
            "- Estimated size / market share / growth trajectory\n"
            "- Key strengths and vulnerabilities\n"
            "- Strategic direction (if discernible)\n\n"
            "## FEATURE_COMPARISON_MATRIX\n"
            "Build a side-by-side comparison of the client's offerings vs. "
            "competitors across key capability dimensions. Use a table format "
            "where rows are features/capabilities and columns are competitors.\n\n"
            "## PRICING_BENCHMARK\n"
            "Map competitor pricing models, tiers, and price points against "
            "the client's current pricing:\n"
            "- Pricing models used (subscription, per-unit, value-based, etc.)\n"
            "- Entry-level, mid-tier, and premium price points\n"
            "- Discounting and bundling practices\n"
            "- Where the client sits on the price-value spectrum\n\n"
            "## MARKET_GAPS\n"
            "Identify specific gaps and underserved niches:\n"
            "- Customer segments competitors overlook\n"
            "- Capability gaps no competitor adequately addresses\n"
            "- Geographic or demographic white space\n"
            "- Emerging needs not yet met by existing solutions\n\n"
            "## DIFFERENTIATION_STRATEGY\n"
            "Recommend a differentiation roadmap:\n"
            "- Positioning statement alternatives\n"
            "- Unique value propositions to double down on\n"
            "- Feature or service investments that widen the moat\n"
            "- Brand and messaging differentiation opportunities\n"
            "- Partnership or ecosystem plays\n\n"
            "## COMPETITIVE_SWOT\n"
            "Produce a SWOT analysis focused specifically on the client's "
            "competitive position:\n"
            "- Strengths relative to competitors\n"
            "- Weaknesses competitors exploit or could exploit\n"
            "- Opportunities arising from competitor blind spots\n"
            "- Threats from competitor moves or new entrants\n\n"
            "After the sections above, provide:\n\n"
            "## FINDINGS\n"
            "List key findings as bullet points. Each should follow the format:\n"
            "- [TYPE] Title: Description (Evidence: ...) (Impact: ...)\n"
            "TYPE must be one of: STRENGTH, WEAKNESS, OPPORTUNITY, THREAT, "
            "OBSERVATION, GAP, RISK\n\n"
            "## RECOMMENDATIONS\n"
            "List prioritised recommendations. Each should follow the format:\n"
            "- [PRIORITY] Title: Description | Effort: EFFORT_LEVEL | "
            "Impact: impact_description | Steps: step1; step2; step3 | "
            "KPIs: kpi1; kpi2\n"
            "PRIORITY must be one of: CRITICAL, HIGH, MEDIUM, LOW\n"
            "EFFORT_LEVEL must be one of: QUICK_WIN, SHORT_TERM, MEDIUM_TERM, LONG_TERM\n\n"
            "## KPIS\n"
            "List KPIs to track competitive health:\n"
            "- KPI Name | Current: value | Target: value | Frequency: frequency\n\n"
            "## ACTION_ITEMS\n"
            "List concrete next steps:\n"
            "- [PRIORITY] Action description | Deadline: timeframe\n\n"
            "## FOLLOW_UP_QUESTIONS\n"
            "List 3-5 questions that would deepen this analysis if answered.\n\n"
            "## EXECUTIVE_SUMMARY\n"
            "A concise 2-4 paragraph executive summary of the competitive "
            "analysis covering the most critical findings and top recommendations."
        )

        return "\n\n".join(parts)

    # ------------------------------------------------------------------
    # Response parsing
    # ------------------------------------------------------------------

    def parse_response(self, response_text: str, business_name: str) -> AgentReport:
        """Parse the structured LLM response into an AgentReport."""
        report = AgentReport(
            agent_name=self.name,
            agent_display_name=self.display_name,
            business_name=business_name,
        )

        # --- Extract named sections ---
        for key, display_title in _SECTION_KEYS:
            content = self._extract_section(response_text, key)
            if content:
                report.sections[display_title] = content.strip()

        # --- Executive summary ---
        exec_summary = self._extract_section(response_text, "EXECUTIVE_SUMMARY")
        if exec_summary:
            report.executive_summary = exec_summary.strip()

        # --- Findings ---
        findings_block = self._extract_section(response_text, "FINDINGS")
        if findings_block:
            report.findings = self._parse_findings(findings_block)

        # --- Recommendations ---
        recs_block = self._extract_section(response_text, "RECOMMENDATIONS")
        if recs_block:
            report.recommendations = self._parse_recommendations(recs_block)

        # --- KPIs ---
        kpis_block = self._extract_section(response_text, "KPIS")
        if kpis_block:
            report.kpis = self._parse_kpis(kpis_block)

        # --- Action items ---
        actions_block = self._extract_section(response_text, "ACTION_ITEMS")
        if actions_block:
            report.action_items = self._parse_action_items(actions_block)

        # --- Follow-up questions ---
        fq_block = self._extract_section(response_text, "FOLLOW_UP_QUESTIONS")
        if fq_block:
            report.follow_up_questions = [
                line.strip().lstrip("- ").strip()
                for line in fq_block.strip().splitlines()
                if line.strip() and line.strip() != "-"
            ]

        report.data_sources = ["business_profile", "financial_profile", "industry_knowledge"]
        report.confidence_notes = (
            "Competitor data is inferred from industry knowledge and the "
            "provided business profile. Validate competitor pricing and "
            "market-share estimates with primary research."
        )

        return report

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _extract_section(text: str, section_key: str) -> Optional[str]:
        """Extract content between ``## SECTION_KEY`` and the next ``## ``."""
        pattern = rf"##\s*{re.escape(section_key)}\s*\n(.*?)(?=\n##\s|\Z)"
        match = re.search(pattern, text, re.DOTALL)
        return match.group(1).strip() if match else None

    @staticmethod
    def _parse_findings(block: str) -> list[Finding]:
        """Parse finding bullet points into Finding objects."""
        findings: list[Finding] = []
        pattern = re.compile(
            r"-\s*\[(?P<ftype>[A-Z_]+)\]\s*(?P<title>[^:]+):\s*(?P<desc>.+)",
            re.IGNORECASE,
        )
        for line in block.strip().splitlines():
            m = pattern.match(line.strip())
            if not m:
                continue
            ftype_str = m.group("ftype").strip().upper()
            description = m.group("desc").strip()

            # Extract optional evidence and impact from parentheses
            evidence = ""
            impact = ""
            ev_match = re.search(r"\(Evidence:\s*([^)]+)\)", description)
            if ev_match:
                evidence = ev_match.group(1).strip()
                description = description.replace(ev_match.group(0), "").strip()
            imp_match = re.search(r"\(Impact:\s*([^)]+)\)", description)
            if imp_match:
                impact = imp_match.group(1).strip()
                description = description.replace(imp_match.group(0), "").strip()

            try:
                finding_type = FindingType(ftype_str.lower())
            except ValueError:
                finding_type = FindingType.OBSERVATION

            findings.append(
                Finding(
                    finding_type=finding_type,
                    title=m.group("title").strip(),
                    description=description,
                    evidence=evidence,
                    impact=impact,
                )
            )
        return findings

    @staticmethod
    def _parse_recommendations(block: str) -> list[Recommendation]:
        """Parse recommendation bullet points into Recommendation objects."""
        recommendations: list[Recommendation] = []
        pattern = re.compile(
            r"-\s*\[(?P<priority>[A-Z_]+)\]\s*(?P<title>[^:]+):\s*(?P<rest>.+)",
            re.IGNORECASE,
        )
        for line in block.strip().splitlines():
            m = pattern.match(line.strip())
            if not m:
                continue

            rest = m.group("rest").strip()

            # Parse pipe-delimited fields
            parts = [p.strip() for p in rest.split("|")]
            description = parts[0] if parts else rest

            effort = EffortLevel.MEDIUM_TERM
            estimated_impact = ""
            action_steps: list[str] = []
            kpis: list[str] = []

            for part in parts[1:]:
                key_val = part.split(":", 1)
                if len(key_val) != 2:
                    continue
                key = key_val[0].strip().lower()
                val = key_val[1].strip()
                if key == "effort":
                    try:
                        effort = EffortLevel(val.strip().lower())
                    except ValueError:
                        effort = EffortLevel.MEDIUM_TERM
                elif key == "impact":
                    estimated_impact = val
                elif key == "steps":
                    action_steps = [s.strip() for s in val.split(";") if s.strip()]
                elif key == "kpis":
                    kpis = [s.strip() for s in val.split(";") if s.strip()]

            try:
                priority = Priority(m.group("priority").strip().lower())
            except ValueError:
                priority = Priority.MEDIUM

            recommendations.append(
                Recommendation(
                    title=m.group("title").strip(),
                    description=description,
                    priority=priority,
                    effort=effort,
                    estimated_impact=estimated_impact,
                    action_steps=action_steps,
                    kpis=kpis,
                )
            )
        return recommendations

    @staticmethod
    def _parse_kpis(block: str) -> list[KPI]:
        """Parse KPI bullet points into KPI objects."""
        kpis: list[KPI] = []
        for line in block.strip().splitlines():
            line = line.strip().lstrip("- ").strip()
            if not line:
                continue
            parts = [p.strip() for p in line.split("|")]
            name = parts[0] if parts else line
            current_value = ""
            target_value = ""
            frequency = ""
            for part in parts[1:]:
                key_val = part.split(":", 1)
                if len(key_val) != 2:
                    continue
                key = key_val[0].strip().lower()
                val = key_val[1].strip()
                if key == "current":
                    current_value = val
                elif key == "target":
                    target_value = val
                elif key == "frequency":
                    frequency = val
            kpis.append(
                KPI(
                    name=name,
                    current_value=current_value,
                    target_value=target_value,
                    frequency=frequency,
                )
            )
        return kpis

    @staticmethod
    def _parse_action_items(block: str) -> list[ActionItem]:
        """Parse action-item bullet points into ActionItem objects."""
        items: list[ActionItem] = []
        pattern = re.compile(
            r"-\s*\[(?P<priority>[A-Z_]+)\]\s*(?P<rest>.+)",
            re.IGNORECASE,
        )
        for line in block.strip().splitlines():
            m = pattern.match(line.strip())
            if not m:
                continue
            rest = m.group("rest").strip()

            # Split on pipe for optional Deadline
            parts = [p.strip() for p in rest.split("|")]
            action_text = parts[0]
            deadline = ""
            for part in parts[1:]:
                key_val = part.split(":", 1)
                if len(key_val) == 2 and key_val[0].strip().lower() == "deadline":
                    deadline = key_val[1].strip()

            try:
                priority = Priority(m.group("priority").strip().lower())
            except ValueError:
                priority = Priority.MEDIUM

            items.append(
                ActionItem(
                    action=action_text,
                    priority=priority,
                    deadline=deadline,
                )
            )
        return items
