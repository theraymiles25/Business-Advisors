"""Cross-Agent Synthesizer Skill.

Ingests all agent reports and extracts every finding and recommendation
into a unified dataset, identifying cross-domain themes, reinforcing
patterns, and information gaps.
"""

from __future__ import annotations


class CrossAgentSynthesizer:
    """Extracts and unifies findings and recommendations from all agent reports.

    This skill produces a comprehensive inventory of every insight generated
    across the 12 upstream agents, groups them by theme, and highlights
    patterns that emerge when findings from different domains are viewed
    together.
    """

    def get_prompt(self, context: str) -> str:
        """Build a cross-agent synthesis prompt.

        Args:
            context: Pre-formatted string containing all agent reports,
                the business profile, and the financial profile.

        Returns:
            A prompt string ready to be sent to the LLM via
            ``BaseAgent.call_skill()``.
        """
        return (
            "You are a strategic synthesis specialist. Your task is to ingest "
            "the complete output of 12 specialized business analysis agents "
            "and produce a unified dataset of every finding and recommendation.\n\n"
            "## INSTRUCTIONS\n\n"
            "### 1. Finding Inventory\n"
            "Extract EVERY finding from all agent reports. For each finding, "
            "record:\n"
            "- Source agent name\n"
            "- Finding type (Strength, Weakness, Opportunity, Threat, "
            "Observation, Gap, Risk)\n"
            "- Title and description\n"
            "- Supporting evidence or data points\n"
            "- Estimated business impact (quantified where possible)\n\n"
            "### 2. Recommendation Inventory\n"
            "Extract EVERY recommendation from all agent reports. For each, "
            "record:\n"
            "- Source agent name\n"
            "- Title and description\n"
            "- Priority level and effort level\n"
            "- Estimated impact and action steps\n"
            "- Associated KPIs\n"
            "- Dependencies on other recommendations\n\n"
            "### 3. Cross-Domain Theme Identification\n"
            "Group findings and recommendations into strategic themes that "
            "span multiple agents. Common themes include:\n"
            "- Revenue growth and diversification\n"
            "- Cost optimization and operational efficiency\n"
            "- Talent acquisition and retention\n"
            "- Customer experience and retention\n"
            "- Technology and process modernization\n"
            "- Risk mitigation and compliance\n"
            "- Market positioning and differentiation\n"
            "- Scalability and growth readiness\n\n"
            "For each theme:\n"
            "- List the contributing agents and their specific findings\n"
            "- Assess the confidence level (how many agents corroborate)\n"
            "- Identify any data gaps that weaken the theme\n\n"
            "### 4. Reinforcement Patterns\n"
            "Identify cases where multiple agents independently reach the "
            "same conclusion. These are high-confidence findings. Examples:\n"
            "- If both Customer Intelligence and Sales & Marketing flag "
            "customer churn, this is a reinforced concern.\n"
            "- If Financial Health, Revenue Model, and Scaling all point "
            "to pricing issues, this is a critical theme.\n\n"
            "### 5. Orphaned Findings\n"
            "Flag any findings that appear in only one agent's report and "
            "have no corroboration. These need additional investigation or "
            "should be treated with lower confidence.\n\n"
            "### 6. Information Gaps\n"
            "Identify any business domains or strategic questions that are "
            "NOT adequately covered by the existing agent reports. Note what "
            "additional data or analysis would be needed.\n\n"
            "## OUTPUT FORMAT\n\n"
            "## FINDING_INVENTORY\n"
            "Produce a comprehensive table with columns:\n"
            "| # | Source Agent | Type | Title | Description | Evidence | "
            "Impact | Confidence |\n\n"
            "## RECOMMENDATION_INVENTORY\n"
            "Produce a comprehensive table with columns:\n"
            "| # | Source Agent | Title | Priority | Effort | Impact | "
            "Dependencies |\n\n"
            "## CROSS_DOMAIN_THEMES\n"
            "For each theme, list contributing agents, findings, and "
            "confidence level.\n\n"
            "## REINFORCEMENT_PATTERNS\n"
            "List cases where 2+ agents corroborate a finding.\n\n"
            "## ORPHANED_FINDINGS\n"
            "List single-source findings with low corroboration.\n\n"
            "## INFORMATION_GAPS\n"
            "List gaps in the collective analysis.\n\n"
            "---\n\n"
            f"{context}"
        )
