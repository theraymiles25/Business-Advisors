"""Unified Action Plan Builder Skill.

Creates the master 30/60/90-day action plan by pulling the top priorities
from all agents, sequencing them by dependency and resource availability,
and organizing them into concrete weekly milestones.
"""

from __future__ import annotations


class UnifiedActionPlanBuilder:
    """Builds a phased 30/60/90-day plan from prioritized recommendations.

    The plan respects financial constraints, dependency chains between
    initiatives, resource availability, and sequencing logic. Each phase
    includes specific deliverables, owners, milestones, and success
    criteria.
    """

    def get_prompt(self, context: str) -> str:
        """Build a unified action plan prompt.

        Args:
            context: Pre-formatted string containing prioritized
                recommendations, conflict resolutions, the business profile,
                and the financial profile.

        Returns:
            A prompt string ready to be sent to the LLM via
            ``BaseAgent.call_skill()``.
        """
        return (
            "You are a strategic implementation planner. Your task is to "
            "translate the prioritized recommendations from the ICE ranking "
            "into a concrete, executable 30/60/90-day action plan.\n\n"
            "## PLANNING PRINCIPLES\n\n"
            "1. **Dependency Sequencing:** Never schedule a task before its "
            "prerequisites are complete. Map the dependency graph first.\n"
            "2. **Resource Realism:** The plan must respect the business's "
            "available budget (growth, marketing, hiring) and team capacity.\n"
            "3. **Quick Wins First:** Front-load high-impact, low-effort "
            "items in the first 30 days to build momentum.\n"
            "4. **Risk Mitigation Early:** Address critical risks before "
            "investing in growth initiatives.\n"
            "5. **Parallel Streams:** Where possible, run independent "
            "workstreams in parallel to maximize throughput.\n"
            "6. **Measurable Milestones:** Every phase must have clear, "
            "measurable checkpoints.\n\n"
            "## 30-DAY PLAN (Weeks 1-4)\n\n"
            "Focus: Quick wins, critical risk fixes, foundation building.\n\n"
            "For each week, provide:\n"
            "- **Week N: Theme** (e.g., 'Week 1: Foundation & Quick Wins')\n"
            "- Specific actions with owners and deliverables\n"
            "- Resources required (budget, hours, tools)\n"
            "- Success criteria for the week\n"
            "- Risks and contingencies\n\n"
            "Include:\n"
            "- All QUICK_WIN items from the priority ranking\n"
            "- Any critical risk mitigations from Risk & Compliance\n"
            "- Process fixes from Operations Efficiency that unblock other work\n"
            "- Financial housekeeping from Financial Health (collections, "
            "expense cuts)\n\n"
            "## 60-DAY PLAN (Weeks 5-8)\n\n"
            "Focus: Medium-term initiatives, building on 30-day wins.\n\n"
            "For each two-week sprint, provide:\n"
            "- **Sprint N: Theme**\n"
            "- Specific initiatives with scope, owners, and milestones\n"
            "- Budget allocation from available growth/marketing funds\n"
            "- Dependencies on 30-day deliverables\n"
            "- KPIs to track progress\n\n"
            "Include:\n"
            "- Revenue Model improvements and pricing changes\n"
            "- Sales & Marketing campaign launches\n"
            "- Talent & Team hiring or restructuring\n"
            "- Product/service development initiatives\n"
            "- SOP documentation and process formalization\n\n"
            "## 90-DAY PLAN (Weeks 9-12)\n\n"
            "Focus: Strategic investments, scaling preparation, long-horizon "
            "items.\n\n"
            "For each two-week sprint, provide:\n"
            "- **Sprint N: Theme**\n"
            "- Strategic initiatives with scope and expected outcomes\n"
            "- Investment decisions and budget commits\n"
            "- Dependencies on 60-day deliverables\n"
            "- Leading indicators that the strategy is working\n\n"
            "Include:\n"
            "- Scaling infrastructure and systems\n"
            "- New market or customer segment entry\n"
            "- Competitive positioning moves\n"
            "- Long-term talent development\n"
            "- Technology investments\n\n"
            "## OUTPUT FORMAT\n\n"
            "## 30_DAY_PLAN\n"
            "Detailed week-by-week breakdown.\n\n"
            "## 60_DAY_PLAN\n"
            "Sprint-by-sprint breakdown for weeks 5-8.\n\n"
            "## 90_DAY_PLAN\n"
            "Sprint-by-sprint breakdown for weeks 9-12.\n\n"
            "## RESOURCE_BUDGET\n"
            "Estimated resource allocation across the 90 days:\n"
            "| Category | 30-Day | 60-Day | 90-Day | Total |\n\n"
            "## DEPENDENCY_MAP\n"
            "List the critical dependency chains:\n"
            "- Initiative A -> Initiative B -> Initiative C\n\n"
            "## MILESTONE_CHECKLIST\n"
            "End-of-month checkpoints:\n"
            "- Month 1 Success Criteria: [list]\n"
            "- Month 2 Success Criteria: [list]\n"
            "- Month 3 Success Criteria: [list]\n\n"
            "## CONTINGENCY_PLANS\n"
            "For the top 3 risks that could derail the plan, provide "
            "fallback actions and trigger conditions.\n\n"
            "---\n\n"
            f"{context}"
        )
