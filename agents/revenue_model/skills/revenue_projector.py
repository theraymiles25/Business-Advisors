"""Revenue Projector Skill.

Models what-if revenue scenarios across conservative, moderate, and aggressive
growth trajectories over 12-month and 36-month horizons, quantifying the
impact of pricing changes, new revenue streams, and market expansion.
"""

from __future__ import annotations


class RevenueProjector:
    """Models multi-scenario revenue projections with key assumptions."""

    SKILL_NAME = "revenue_projector"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for revenue scenario modeling.

        Args:
            context: Formatted business and financial profile text from the
                     agent.

        Returns:
            A prompt string instructing the LLM to build multi-scenario
            revenue projections.
        """
        return f"""\
Analyze the following business information and produce detailed
**Revenue Projections** across three growth scenarios. Ground every
estimate in the business's current financials, industry benchmarks, and
clearly stated assumptions.

---

## BASELINE_ANALYSIS

Before projecting, establish the baseline:

1. **Current Annual Revenue** -- state or estimate from available data.
2. **Current Monthly Revenue Run Rate** -- trailing average if available.
3. **Revenue Growth Trajectory** -- historical growth rate or directional
   assessment (accelerating / steady / decelerating).
4. **Revenue Composition** -- breakdown by stream, segment, or offering.
5. **Seasonality Patterns** -- any known or inferred seasonal variation.
6. **Key Growth Drivers** -- what has been fueling growth (or stagnation).
7. **Key Growth Constraints** -- what is limiting further growth today.

---

## SCENARIO_DEFINITIONS

Define three scenarios with distinct assumptions:

### Conservative Scenario
- Assumptions: No major changes to pricing, offerings, or go-to-market.
  Organic growth only. Market conditions remain stable or slightly
  challenging.
- Growth levers: existing customer expansion, modest new customer
  acquisition, natural price adjustments.

### Moderate Scenario
- Assumptions: Implements recommended pricing changes and launches one
  new revenue stream. Modest increase in sales and marketing investment.
  Market conditions are favorable.
- Growth levers: pricing optimization, one new stream, improved
  retention, expanded customer acquisition.

### Aggressive Scenario
- Assumptions: Full revenue diversification strategy. New market entry.
  Significant pricing overhaul. Increased investment in growth.
  Favorable market conditions and successful execution.
- Growth levers: all moderate levers plus new markets, additional
  streams, strategic partnerships, and potential M&A or licensing.

---

## PROJECTIONS_12_MONTH

For each scenario, provide a month-by-month or quarterly revenue forecast
for the next 12 months:

| Quarter | Conservative | Moderate | Aggressive |
|---------|-------------|----------|------------|
| Q1      |             |          |            |
| Q2      |             |          |            |
| Q3      |             |          |            |
| Q4      |             |          |            |
| **Annual Total** |    |          |            |

For each scenario include:
- Annual revenue estimate
- Year-over-year growth rate
- Revenue mix shift (if applicable)
- Required investment to achieve this scenario
- Primary risk factor that could derail this projection

---

## PROJECTIONS_36_MONTH

Provide annual projections for Years 1, 2, and 3:

| Year | Conservative | Moderate | Aggressive |
|------|-------------|----------|------------|
| Y1   |             |          |            |
| Y2   |             |          |            |
| Y3   |             |          |            |
| **CAGR** |         |          |            |

For each scenario include:
- Compound annual growth rate (CAGR)
- Cumulative revenue over 3 years
- Profit margin trajectory (improving / stable / declining)
- Break-even timeline for new investments

---

## SENSITIVITY_ANALYSIS

Identify the 3-5 variables that most affect revenue outcomes and model
the sensitivity:

| Variable | Base Case | Bear Case (-20%) | Bull Case (+20%) | Revenue Impact |
|----------|-----------|-------------------|-------------------|----------------|

Variables to consider:
- Customer acquisition rate
- Average deal size / ARPU
- Churn rate / retention
- Pricing changes
- New stream adoption rate
- Market growth rate

---

## SCENARIO_COMPARISON_AND_RECOMMENDATION

1. **Expected Value** -- probability-weighted revenue estimate combining
   all three scenarios (assign subjective probabilities).
2. **Risk-Adjusted Return** -- which scenario offers the best
   risk-adjusted revenue per dollar invested?
3. **Recommended Path** -- which scenario (or blend) should the business
   target, and why?
4. **Milestones and Decision Points** -- what triggers should cause the
   business to shift between scenarios (upgrade ambition or pull back)?
5. **Investment Requirements** -- capital, headcount, and capability
   needed for each scenario.

---

BUSINESS CONTEXT:
{context}
"""
