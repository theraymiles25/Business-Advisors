"""SWOT Builder Skill - Generates SWOT analysis from agent findings.

Synthesizes findings from one or more agent reports into a structured
Strengths / Weaknesses / Opportunities / Threats analysis, with scoring,
prioritization, and strategic implications.
"""

from __future__ import annotations

from typing import Optional

from models.agent_report import AgentReport, Finding, FindingType
from models.business_profile import BusinessProfile, SWOTAnalysis


class SWOTBuilderSkill:
    """Builds comprehensive SWOT analyses from agent findings and business data.

    Can extract SWOT items from structured Finding objects, merge multiple
    agents' findings, and generate prompts for LLM-powered deeper analysis.
    """

    # ------------------------------------------------------------------
    # Prompt generation
    # ------------------------------------------------------------------

    def get_prompt(
        self,
        profile: BusinessProfile,
        reports: Optional[list[AgentReport]] = None,
    ) -> str:
        """Return a prompt for the LLM to generate a comprehensive SWOT analysis.

        Args:
            profile: The business profile.
            reports: Optional list of agent reports whose findings inform the SWOT.

        Returns:
            A structured SWOT prompt string.
        """
        context = self.format_context(profile, reports)

        return (
            "You are a strategic business analyst. Generate a comprehensive SWOT "
            "analysis for the business described below.\n\n"
            f"{context}\n\n"
            "INSTRUCTIONS:\n"
            "1. Identify 5-8 items for each SWOT quadrant.\n"
            "2. For each item, provide:\n"
            "   - A concise title (5-10 words)\n"
            "   - A detailed description (2-3 sentences)\n"
            "   - Impact rating: High / Medium / Low\n"
            "   - Evidence or reasoning supporting the classification\n"
            "3. After the four quadrants, provide:\n"
            "   a. SO Strategies (use Strengths to capitalize on Opportunities)\n"
            "   b. WO Strategies (address Weaknesses to pursue Opportunities)\n"
            "   c. ST Strategies (use Strengths to defend against Threats)\n"
            "   d. WT Strategies (minimize Weaknesses and avoid Threats)\n"
            "4. Rank the top 3 most impactful items across all quadrants.\n\n"
            "FORMAT:\n"
            "## Strengths\n"
            "1. **[Title]** - [Description] (Impact: High/Medium/Low)\n"
            "   Evidence: [reasoning]\n\n"
            "(Repeat for Weaknesses, Opportunities, Threats)\n\n"
            "## Strategic Implications\n"
            "### SO Strategies\n"
            "...\n"
            "### WO Strategies\n"
            "...\n"
            "### ST Strategies\n"
            "...\n"
            "### WT Strategies\n"
            "...\n\n"
            "## Top 3 Critical Items\n"
            "1. ...\n"
        )

    def format_context(
        self,
        profile: BusinessProfile,
        reports: Optional[list[AgentReport]] = None,
    ) -> str:
        """Build a context block from the business profile and optional agent reports.

        Args:
            profile: The business profile.
            reports: Optional agent reports to extract findings from.

        Returns:
            A formatted context string.
        """
        lines = [
            "BUSINESS CONTEXT:",
            f"  Name: {profile.business_name}",
            f"  Industry: {profile.industry}",
        ]
        if profile.sub_industry:
            lines.append(f"  Sub-Industry: {profile.sub_industry}")
        if profile.years_in_operation is not None:
            lines.append(f"  Years: {profile.years_in_operation}")
        if profile.team_size is not None:
            lines.append(f"  Team Size: {profile.team_size}")
        if profile.value_proposition:
            lines.append(f"  Value Proposition: {profile.value_proposition}")
        if profile.offerings:
            lines.append(f"  Offerings: {', '.join(o.name for o in profile.offerings)}")
        if profile.current_challenges:
            lines.append("  Challenges: " + "; ".join(profile.current_challenges))
        if profile.goals_short_term:
            lines.append("  Short-Term Goals: " + "; ".join(profile.goals_short_term))

        # Existing SWOT if any
        if profile.swot:
            lines.append("\nEXISTING SWOT (to refine and expand):")
            if profile.swot.strengths:
                lines.append(f"  Strengths: {'; '.join(profile.swot.strengths)}")
            if profile.swot.weaknesses:
                lines.append(f"  Weaknesses: {'; '.join(profile.swot.weaknesses)}")
            if profile.swot.opportunities:
                lines.append(f"  Opportunities: {'; '.join(profile.swot.opportunities)}")
            if profile.swot.threats:
                lines.append(f"  Threats: {'; '.join(profile.swot.threats)}")

        # Agent findings
        if reports:
            lines.append("\nAGENT FINDINGS:")
            for report in reports:
                if report.findings:
                    lines.append(f"\n  --- {report.agent_display_name} ---")
                    for f in report.findings:
                        lines.append(
                            f"  [{f.finding_type.value.upper()}] {f.title}: {f.description}"
                        )

        return "\n".join(lines)

    # ------------------------------------------------------------------
    # SWOT extraction from findings
    # ------------------------------------------------------------------

    def extract_swot_from_findings(
        self, findings: list[Finding]
    ) -> SWOTAnalysis:
        """Extract a SWOTAnalysis from a list of Finding objects.

        Maps FindingType values to SWOT quadrants:
            - STRENGTH -> Strengths
            - WEAKNESS, GAP -> Weaknesses
            - OPPORTUNITY -> Opportunities
            - THREAT, RISK -> Threats
            - OBSERVATION -> placed by keyword heuristic

        Args:
            findings: List of Finding objects.

        Returns:
            A SWOTAnalysis model.
        """
        strengths: list[str] = []
        weaknesses: list[str] = []
        opportunities: list[str] = []
        threats: list[str] = []

        for f in findings:
            item_text = f"{f.title}: {f.description}"

            if f.finding_type == FindingType.STRENGTH:
                strengths.append(item_text)
            elif f.finding_type in (FindingType.WEAKNESS, FindingType.GAP):
                weaknesses.append(item_text)
            elif f.finding_type == FindingType.OPPORTUNITY:
                opportunities.append(item_text)
            elif f.finding_type in (FindingType.THREAT, FindingType.RISK):
                threats.append(item_text)
            elif f.finding_type == FindingType.OBSERVATION:
                quadrant = self._classify_observation(f)
                if quadrant == "strength":
                    strengths.append(item_text)
                elif quadrant == "weakness":
                    weaknesses.append(item_text)
                elif quadrant == "opportunity":
                    opportunities.append(item_text)
                else:
                    threats.append(item_text)

        return SWOTAnalysis(
            strengths=strengths,
            weaknesses=weaknesses,
            opportunities=opportunities,
            threats=threats,
        )

    def merge_swot_analyses(self, analyses: list[SWOTAnalysis]) -> SWOTAnalysis:
        """Merge multiple SWOT analyses into one, deduplicating items.

        Args:
            analyses: List of SWOTAnalysis objects.

        Returns:
            A combined SWOTAnalysis with duplicates removed.
        """
        strengths: list[str] = []
        weaknesses: list[str] = []
        opportunities: list[str] = []
        threats: list[str] = []

        seen: set[str] = set()

        for swot in analyses:
            for item in swot.strengths:
                key = item.lower().strip()
                if key not in seen:
                    seen.add(key)
                    strengths.append(item)
            for item in swot.weaknesses:
                key = item.lower().strip()
                if key not in seen:
                    seen.add(key)
                    weaknesses.append(item)
            for item in swot.opportunities:
                key = item.lower().strip()
                if key not in seen:
                    seen.add(key)
                    opportunities.append(item)
            for item in swot.threats:
                key = item.lower().strip()
                if key not in seen:
                    seen.add(key)
                    threats.append(item)

        return SWOTAnalysis(
            strengths=strengths,
            weaknesses=weaknesses,
            opportunities=opportunities,
            threats=threats,
        )

    def build_from_reports(self, reports: list[AgentReport]) -> SWOTAnalysis:
        """Build a comprehensive SWOT by extracting from all agent reports.

        Args:
            reports: List of agent reports.

        Returns:
            A merged SWOTAnalysis.
        """
        individual_swots = []
        for report in reports:
            if report.findings:
                swot = self.extract_swot_from_findings(report.findings)
                individual_swots.append(swot)
        if not individual_swots:
            return SWOTAnalysis()
        return self.merge_swot_analyses(individual_swots)

    def format_swot_markdown(self, swot: SWOTAnalysis) -> str:
        """Render a SWOTAnalysis as a Markdown document.

        Args:
            swot: The SWOT analysis.

        Returns:
            Markdown-formatted string.
        """
        lines = ["## SWOT Analysis\n"]

        sections = [
            ("Strengths", swot.strengths, "+"),
            ("Weaknesses", swot.weaknesses, "-"),
            ("Opportunities", swot.opportunities, "*"),
            ("Threats", swot.threats, "!"),
        ]

        for title, items, icon in sections:
            lines.append(f"### {title}\n")
            if items:
                for item in items:
                    lines.append(f"- {icon} {item}")
            else:
                lines.append("- *(none identified)*")
            lines.append("")

        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    _POSITIVE_KEYWORDS = frozenset([
        "strong", "advantage", "lead", "excellent", "robust",
        "well", "positive", "growing", "efficient", "established",
    ])
    _NEGATIVE_KEYWORDS = frozenset([
        "weak", "lack", "gap", "miss", "poor", "decline",
        "risk", "threat", "vulnerable", "insufficient", "slow",
    ])
    _OPPORTUNITY_KEYWORDS = frozenset([
        "opportunity", "growth", "expand", "potential", "emerging",
        "trend", "market", "demand", "untapped", "new",
    ])

    def _classify_observation(self, finding: Finding) -> str:
        """Classify an OBSERVATION finding into the most likely SWOT quadrant.

        Uses simple keyword matching on the title and description.

        Args:
            finding: The observation Finding.

        Returns:
            One of 'strength', 'weakness', 'opportunity', 'threat'.
        """
        text = f"{finding.title} {finding.description}".lower()

        positive_count = sum(1 for kw in self._POSITIVE_KEYWORDS if kw in text)
        negative_count = sum(1 for kw in self._NEGATIVE_KEYWORDS if kw in text)
        opportunity_count = sum(1 for kw in self._OPPORTUNITY_KEYWORDS if kw in text)

        if opportunity_count > positive_count and opportunity_count > negative_count:
            return "opportunity"
        if positive_count > negative_count:
            return "strength"
        if negative_count > 0:
            return "weakness"
        return "observation"  # will default to threats for safety
