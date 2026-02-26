"""Growth Modeler Skill.

Projects headcount, revenue, customer volume, and infrastructure
requirements at 2x, 5x, and 10x growth multiples relative to the
business's current baseline.
"""

from __future__ import annotations


class GrowthModeler:
    """Projects business metrics at 2x, 5x, and 10x growth scenarios."""

    SKILL_NAME = "growth_modeler"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for multi-scenario growth modeling.

        Args:
            context: Formatted business and financial profile text
                from the agent.

        Returns:
            A prompt string instructing the LLM to produce detailed
            growth projections at three scale multiples.
        """
        return f"""\
Analyze the following business and financial data to produce detailed
growth projections at three scale multiples: **2x**, **5x**, and **10x**
relative to the current baseline.

---

## CURRENT BASELINE

First, establish the current baseline by extracting or estimating:
- Annual revenue
- Monthly recurring revenue (if applicable)
- Headcount (full-time equivalents)
- Active customer count
- Revenue per employee
- Revenue per customer
- Gross margin percentage
- Monthly operating expenses

If any metric is unavailable, state the assumption you are using.

---

## 2x GROWTH SCENARIO

Project what the business looks like at **double** its current size:

1. **Revenue** -- Projected annual and monthly revenue. Revenue mix
   by stream if multiple streams exist.
2. **Headcount** -- Total FTEs needed. Break down by department or
   function (e.g., delivery, sales, operations, admin). Note which
   roles are net-new versus existing roles that need additional staff.
3. **Customer Volume** -- Number of active customers or accounts.
   Customer acquisition rate required to reach this level within
   12-18 months.
4. **Operational Throughput** -- Volume of work (projects, orders,
   support tickets, etc.) the business must handle. Compare to
   current capacity.
5. **Infrastructure** -- Key systems, tools, or physical assets that
   must scale. Note anything currently adequate versus needing upgrade.
6. **Unit Economics** -- Expected changes to CAC, LTV, gross margin,
   and revenue per employee at this scale.
7. **Key Assumptions** -- The 3-5 assumptions that must hold for this
   scenario to be achievable.
8. **Estimated Timeline** -- Realistic timeframe to reach 2x given
   current growth trajectory and capacity.

---

## 5x GROWTH SCENARIO

Project the business at **five times** its current size. Cover the
same categories as the 2x scenario, plus:

- **Organizational Structure** -- Does the org need a management layer
  that does not exist today? Describe the likely reporting structure.
- **Revenue Model Shifts** -- Does the pricing or delivery model need
  to change to support 5x volume efficiently?
- **Capital Requirements** -- Estimated investment required to fund
  the transition from current state to 5x. Break into hiring,
  technology, marketing, and working capital.

---

## 10x GROWTH SCENARIO

Project the business at **ten times** its current size. Cover all
categories from 5x, plus:

- **Business Model Evolution** -- At 10x, does the core business model
  still work or must it fundamentally change (e.g., productize services,
  build a platform, enter new markets)?
- **Leadership Requirements** -- What C-suite or senior leadership
  roles become essential?
- **Risk Factors** -- The top 5 risks that could prevent reaching 10x,
  and mitigation strategies for each.

---

## SCENARIO COMPARISON TABLE

Conclude with a comparison table summarizing all three scenarios side
by side across: revenue, headcount, customers, gross margin, revenue
per employee, estimated timeline, and capital required.

Format your response with clear markdown headers using `## SECTION_NAME`
markers for each major section.

---

BUSINESS AND FINANCIAL CONTEXT:
{context}
"""
