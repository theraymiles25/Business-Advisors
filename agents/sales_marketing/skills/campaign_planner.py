"""Campaign Planner Skill.

Creates 30/60/90-day marketing action plans with specific tactics,
budgets, KPIs, and deliverables for each phase.
"""

from __future__ import annotations


class CampaignPlanner:
    """Creates phased 30/60/90-day marketing campaign plans."""

    SKILL_NAME = "campaign_planner"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for phased campaign planning.

        Args:
            context: Formatted business and financial profile text
                from the agent.

        Returns:
            A prompt string instructing the LLM to produce three
            phased campaign plans with full tactical detail.
        """
        return f"""\
Analyze the following business information and produce a comprehensive
**30/60/90-Day Marketing Campaign Plan**. Each phase should build on the
previous one, creating compounding momentum. Budget recommendations must
respect the business's actual financial constraints.

---

## CAMPAIGN_OVERVIEW

Before detailing each phase, provide:
1. **Campaign Theme** -- A unifying strategic theme that ties all three
   phases together (e.g., "Establish Authority", "Launch & Learn",
   "Scale What Works").
2. **Primary Objective** -- The single most important business outcome
   these campaigns aim to achieve.
3. **Target Audience** -- The primary segment these campaigns address.
4. **Success Definition** -- What "winning" looks like at the end of 90
   days, in measurable terms.

---

## 30_DAY_SPRINT

**Phase: Quick Wins & Foundation** (Days 1-30)

1. **Phase Goal** -- The specific, measurable objective for this phase.
2. **Core Strategy** -- The overarching approach in 2-3 sentences.
3. **Tactics** -- For each tactic, provide:
   - Tactic name and description.
   - Channel (where it executes).
   - Specific deliverables (e.g., "5 LinkedIn posts", "1 landing page",
     "email sequence with 4 emails").
   - Owner role (who is responsible).
   - Timeline within the 30 days (Week 1, Week 2, etc.).
4. **Messaging Focus** -- The primary message and call to action.
5. **Budget Breakdown** -- Itemized costs for this phase:
   - Ad spend by channel.
   - Tool/software costs.
   - Content creation costs (in-house or outsourced).
   - Total phase budget.
6. **Expected Outcomes** -- Realistic, quantified expectations.
7. **KPIs** -- 3-5 metrics to measure success, with target values.
8. **Go/No-Go Criteria** -- What results are needed to justify
   continuing to the next phase.

---

## 60_DAY_BUILD

**Phase: Momentum & Optimization** (Days 31-60)

1. **Phase Goal** -- Building on 30-day results.
2. **Core Strategy** -- How this phase evolves from the sprint.
3. **Tactics** -- Same detail level as the 30-day phase. Emphasize:
   - Scaling what worked in Phase 1.
   - Testing new channels or approaches.
   - Building systems and automations.
4. **Messaging Focus** -- Evolved messaging based on Phase 1 learnings.
5. **Budget Breakdown** -- Itemized costs, noting any increases from
   Phase 1 and the justification.
6. **Expected Outcomes** -- Quantified expectations, building on
   Phase 1 baselines.
7. **KPIs** -- Updated targets based on Phase 1 actuals.
8. **Optimization Triggers** -- Specific signals that should trigger
   budget reallocation or tactical pivots.

---

## 90_DAY_SCALE

**Phase: Systematic Growth** (Days 61-90)

1. **Phase Goal** -- Scaling proven channels and tactics.
2. **Core Strategy** -- Transition from testing to systematic execution.
3. **Tactics** -- Same detail level. Emphasize:
   - Doubling down on highest-ROI channels.
   - Implementing longer-cycle strategies (SEO, partnerships, PR).
   - Building repeatable playbooks the team can sustain.
4. **Messaging Focus** -- Refined messaging based on 60 days of data.
5. **Budget Breakdown** -- Itemized costs for the scaling phase.
6. **Expected Outcomes** -- Quantified expectations anchored in
   actual Phase 1 and Phase 2 performance.
7. **KPIs** -- Mature metrics focused on efficiency (CAC, ROAS, LTV).
8. **Sustainability Plan** -- How the team maintains these efforts
   beyond 90 days without burnout or budget bloat.

---

## CAMPAIGN_SUMMARY

1. **Total 90-Day Budget** -- Combined budget across all three phases,
   with a contingency buffer recommendation.
2. **Expected 90-Day ROI** -- Projected return based on the tactics
   and spend outlined.
3. **Resource Requirements** -- People, tools, and skills needed to
   execute the full plan. Flag any gaps.
4. **Risk Factors** -- Top 3 risks that could derail the plan and
   mitigation strategies for each.
5. **Decision Framework** -- A simple flowchart or decision tree for
   weekly campaign optimization decisions.

Format your response with clear markdown headers using ## markers.

---

BUSINESS CONTEXT:
{context}
"""
