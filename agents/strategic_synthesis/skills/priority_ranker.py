"""Priority Ranker Skill.

Ranks ALL recommendations from ALL agents into a single prioritized list
using ICE scoring (Impact, Confidence, Ease). Produces a definitive,
ordered ranking that drives the unified action plan.
"""

from __future__ import annotations


class PriorityRanker:
    """Ranks every recommendation across all agents using ICE scoring.

    ICE scoring assigns three dimensions to each recommendation:
    - Impact (1-10): Expected effect on revenue, profitability, or
      strategic position.
    - Confidence (1-10): How certain we are the recommendation will
      produce the expected result, given data quality and assumptions.
    - Ease (1-10): How simple it is to implement given current resources,
      capabilities, and constraints.

    The composite score is I x C x E (max 1000). Recommendations are
    ranked by this composite score to create a single, definitive
    priority list.
    """

    def get_prompt(self, context: str) -> str:
        """Build an ICE priority-ranking prompt.

        Args:
            context: Pre-formatted string containing all agent reports,
                the business profile, and the financial profile.

        Returns:
            A prompt string ready to be sent to the LLM via
            ``BaseAgent.call_skill()``.
        """
        return (
            "You are a strategic prioritization specialist using the ICE "
            "scoring framework. Your task is to evaluate EVERY recommendation "
            "from all 12 agent reports and produce a single, ranked priority "
            "list.\n\n"
            "## ICE SCORING METHODOLOGY\n\n"
            "For each recommendation, assign three scores:\n\n"
            "### Impact (1-10)\n"
            "How much will this move the needle for the business?\n"
            "- 9-10: Transformational -- fundamentally changes revenue, "
            "profitability, or competitive position\n"
            "- 7-8: Significant -- materially improves a key business metric "
            "(>15% improvement)\n"
            "- 5-6: Moderate -- noticeable improvement to operations or "
            "revenue (5-15%)\n"
            "- 3-4: Incremental -- small but measurable improvement (<5%)\n"
            "- 1-2: Marginal -- nice-to-have with minimal business impact\n\n"
            "### Confidence (1-10)\n"
            "How certain are we this will work as expected?\n"
            "- 9-10: Data-backed -- supported by hard financial data and "
            "multiple agent reports\n"
            "- 7-8: Evidence-based -- supported by agent analysis with "
            "reasonable assumptions\n"
            "- 5-6: Inferred -- logical but based on limited data or "
            "industry benchmarks\n"
            "- 3-4: Speculative -- reasonable hypothesis but untested\n"
            "- 1-2: Uncertain -- based on assumptions that may not hold\n\n"
            "### Ease (1-10)\n"
            "How easy is this to implement given current constraints?\n"
            "- 9-10: Trivial -- can be done this week with existing "
            "resources, no dependencies\n"
            "- 7-8: Straightforward -- 1-4 weeks, minimal new resources "
            "needed\n"
            "- 5-6: Moderate -- 1-3 months, some new resources or skills "
            "required\n"
            "- 3-4: Complex -- 3-6 months, significant investment or "
            "organizational change\n"
            "- 1-2: Difficult -- 6+ months, major investment, external "
            "dependencies, high risk\n\n"
            "## SCORING ADJUSTMENTS\n\n"
            "Apply these modifiers when scoring:\n"
            "- **Financial Constraint Penalty:** If the business has limited "
            "cash runway (from Financial Health), reduce Ease scores for "
            "capital-intensive recommendations.\n"
            "- **Dependency Penalty:** If a recommendation depends on another "
            "that hasn't been implemented, reduce Ease by 1-2 points.\n"
            "- **Multi-Agent Corroboration Bonus:** If 2+ agents recommend "
            "the same action, increase Confidence by 1-2 points.\n"
            "- **Risk Mitigation Bonus:** If the recommendation addresses a "
            "critical risk, increase Impact by 1-2 points.\n"
            "- **Quick Win Bonus:** If the recommendation can be done in "
            "under a week, increase Ease by 1 point.\n\n"
            "## OUTPUT FORMAT\n\n"
            "## SCORED_RECOMMENDATIONS\n"
            "For each recommendation, provide:\n"
            "| Rank | Source Agent | Recommendation Title | Impact (I) | "
            "Confidence (C) | Ease (E) | ICE Score (IxCxE) | Scoring "
            "Rationale |\n\n"
            "Sort the table by ICE Score descending.\n\n"
            "## TOP_10_PRIORITIES\n"
            "Expand on the top 10 ranked recommendations with:\n"
            "- Full description\n"
            "- Why it scored highest\n"
            "- Recommended timeline\n"
            "- Dependencies and prerequisites\n"
            "- Expected measurable outcome\n\n"
            "## QUICK_WINS_LIST\n"
            "Extract all recommendations with Ease >= 8 and Impact >= 6. "
            "These are the items to implement this week.\n\n"
            "## DEFERRED_ITEMS\n"
            "List recommendations that scored low on Ease but high on Impact. "
            "These should be planned for the 60-90 day horizon.\n\n"
            "## DEPRIORITIZED_ITEMS\n"
            "List recommendations with ICE scores below 100 that should be "
            "tabled for now, with a brief explanation.\n\n"
            "---\n\n"
            f"{context}"
        )
