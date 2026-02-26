"""Conflict Resolver Skill.

Identifies contradictions between agent recommendations and resolves them
using financial constraints, strategic priorities, and risk tolerance as
the arbitration framework.
"""

from __future__ import annotations


class ConflictResolver:
    """Detects and resolves conflicting recommendations across agents.

    Different agents optimize for different objectives. The Scaling Agent
    may recommend aggressive investment while Financial Health counsels
    cash conservation. This skill systematically identifies these tensions,
    evaluates the tradeoffs, and provides a principled resolution.
    """

    def get_prompt(self, context: str) -> str:
        """Build a conflict-resolution analysis prompt.

        Args:
            context: Pre-formatted string containing all agent reports,
                the business profile, and the financial profile.

        Returns:
            A prompt string ready to be sent to the LLM via
            ``BaseAgent.call_skill()``.
        """
        return (
            "You are a strategic conflict resolution specialist. Your task "
            "is to identify every contradiction, tension, or inconsistency "
            "between recommendations made by different business analysis "
            "agents and provide a principled resolution for each.\n\n"
            "## COMMON CONFLICT PATTERNS\n\n"
            "Systematically check for these conflict types:\n\n"
            "### Resource Allocation Conflicts\n"
            "- **Growth vs. Conservation:** Scaling or Sales & Marketing "
            "recommends investment but Financial Health flags cash constraints.\n"
            "- **Hiring vs. Budget:** Talent & Team recommends new hires but "
            "Financial Health shows limited hiring budget.\n"
            "- **Marketing Spend vs. Unit Economics:** Sales & Marketing "
            "recommends increased spend but Revenue Model shows declining "
            "returns on acquisition.\n\n"
            "### Priority Conflicts\n"
            "- **New Products vs. Operations Fix:** Product Development "
            "recommends launching new offerings but Operations Efficiency "
            "says current delivery is already strained.\n"
            "- **Customer Expansion vs. Retention:** Customer Intelligence "
            "says focus on retention but Sales & Marketing says acquire more.\n"
            "- **SOP Documentation vs. Speed:** SOP Agent recommends "
            "formalizing processes but Scaling says move fast and iterate.\n\n"
            "### Strategic Direction Conflicts\n"
            "- **Specialization vs. Diversification:** Competitive Analysis "
            "recommends niche focus but Revenue Model recommends new streams.\n"
            "- **Premium Positioning vs. Market Share:** Different agents may "
            "disagree on pricing strategy direction.\n"
            "- **Organic Growth vs. Partnership:** Scaling and Competitive "
            "Analysis may suggest different growth vectors.\n\n"
            "### Risk Conflicts\n"
            "- **Risk Tolerance Mismatch:** Risk & Compliance recommends "
            "conservative approach but Scaling recommends bold moves.\n"
            "- **Compliance Cost vs. Growth Investment:** Risk & Compliance "
            "spending competes with growth budget.\n\n"
            "## RESOLUTION FRAMEWORK\n\n"
            "For EACH identified conflict, provide:\n\n"
            "1. **Conflict Statement:** Clearly state what Agent A recommends "
            "and what Agent B recommends, and why they are in tension.\n\n"
            "2. **Root Cause:** Explain why the conflict exists (different "
            "optimization objectives, incomplete information, different time "
            "horizons, etc.).\n\n"
            "3. **Financial Impact Analysis:** Quantify the financial "
            "implications of choosing each side, using data from the "
            "Financial Health report.\n\n"
            "4. **Risk Assessment:** Evaluate the risk of each option. What "
            "is the downside of following Agent A vs. Agent B?\n\n"
            "5. **Resolution:** State your recommended course of action. "
            "Options include:\n"
            "   - Side with Agent A (with justification)\n"
            "   - Side with Agent B (with justification)\n"
            "   - Compromise: a middle path that partially satisfies both\n"
            "   - Sequence: do one first, then the other\n"
            "   - Conditional: choose based on a trigger or milestone\n\n"
            "6. **Implementation Note:** Explain how to execute the "
            "resolution in the 30/60/90-day plan.\n\n"
            "## OUTPUT FORMAT\n\n"
            "## CONFLICTS_IDENTIFIED\n"
            "List each conflict with the agents involved and a brief "
            "description.\n\n"
            "## DETAILED_RESOLUTIONS\n"
            "For each conflict, provide the full resolution using the "
            "framework above.\n\n"
            "## RESOLUTION_SUMMARY_TABLE\n"
            "| # | Conflict | Agent A | Agent B | Resolution Type | "
            "Decision | Confidence |\n\n"
            "## UNRESOLVABLE_TENSIONS\n"
            "If any conflicts cannot be resolved without additional data "
            "from the business owner, list them here with the specific "
            "questions that need answering.\n\n"
            "---\n\n"
            f"{context}"
        )
