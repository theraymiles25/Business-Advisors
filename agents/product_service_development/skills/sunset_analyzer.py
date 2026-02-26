"""Sunset Analyzer Skill.

Identifies offerings that should be considered for discontinuation based on
low margin, low demand, high operational effort, strategic misalignment,
and cannibalisation effects.
"""

from __future__ import annotations


class SunsetAnalyzer:
    """Evaluates each offering for sunset candidacy using multi-factor scoring."""

    SKILL_NAME = "sunset_analyzer"

    # The four core factors that drive a sunset decision.
    SUNSET_FACTORS = [
        "margin_health",
        "demand_trend",
        "operational_burden",
        "strategic_alignment",
    ]

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for identifying sunset candidates.

        Args:
            context: Formatted business and financial profile text from the
                     agent, including offerings, revenue, and margin data.

        Returns:
            A prompt string instructing the LLM to evaluate each offering
            for potential sunsetting.
        """
        return f"""\
Analyze every product and service offering described below and evaluate
whether any should be considered for **sunsetting** (phasing out or
discontinuing).

---

### SUNSET EVALUATION FRAMEWORK

Evaluate each offering against these four factors. An offering that scores
poorly on multiple factors is a strong sunset candidate.

**1. Margin Health** (weight: 30%)
- Is the offering profitable on a fully-loaded basis (including allocated
  overhead, not just direct costs)?
- Has margin been stable, improving, or deteriorating?
- Is the pricing sustainable, or is competitive pressure compressing it?
*Red flag*: Negative or sub-10% gross margin with no clear path to improvement.

**2. Demand Trend** (weight: 25%)
- Is demand growing, stable, or declining?
- How does the pipeline for this offering look over the next 6-12 months?
- Is the broader market for this category expanding or contracting?
*Red flag*: Declining demand for 2+ consecutive periods with no reversal signals.

**3. Operational Burden** (weight: 25%)
- How much time, attention, and resources does this offering consume
  relative to its revenue and profit contribution?
- Does it create bottlenecks, complexity, or distraction for the team?
- Does it require specialised skills that are scarce in the organisation?
- Does supporting this offering prevent investment in higher-value work?
*Red flag*: Disproportionate effort relative to revenue contribution.

**4. Strategic Alignment** (weight: 20%)
- Does this offering support the business's stated goals and direction?
- Does it reinforce the brand positioning and value proposition?
- Does it serve the segments the business wants to grow?
- Does it cannibalise or dilute higher-value offerings?
*Red flag*: Offering pulls the business away from its strategic focus.

---

### OUTPUT FORMAT

For EACH offering in the portfolio, produce a block structured as follows:

## SUNSET_EVAL_START
**Offering**: [Name of the offering]
**Type**: [Product / Service / Hybrid]

**Factor Scores** (1 = very poor, 5 = strong):
| Factor               | Score | Assessment                             |
|----------------------|-------|----------------------------------------|
| Margin Health        | X/5   | [Brief assessment]                     |
| Demand Trend         | X/5   | [Brief assessment]                     |
| Operational Burden   | X/5   | [Brief assessment -- higher = lighter]  |
| Strategic Alignment  | X/5   | [Brief assessment]                     |

**Composite Score**: X.X / 5.0
*(Weighted: Margin 30% + Demand 25% + Burden 25% + Alignment 20%)*

**Sunset Recommendation**: [Keep / Monitor / Sunset Candidate / Immediate Sunset]
- **Keep** (score > 3.5): Offering is healthy; continue or invest.
- **Monitor** (score 2.5 - 3.5): Watch closely; address weak factors.
- **Sunset Candidate** (score 1.5 - 2.5): Develop an exit plan.
- **Immediate Sunset** (score < 1.5): Discontinue as soon as practical.
## SUNSET_EVAL_END

---

For offerings flagged as **Sunset Candidate** or **Immediate Sunset**, provide
a detailed sunset plan:

## SUNSET_PLAN_START
**Offering**: [Name]

**Rationale for Sunsetting**:
[2-3 sentence summary of why this offering should be discontinued]

**Revenue at Risk**: [Estimated annual revenue that would be lost]

**Customer Migration Path**:
- How many customers are currently using this offering?
- Which existing or planned offering can absorb these customers?
- What incentive or transition support should be provided?

**Internal Impact**:
- What resources (people, tools, processes) would be freed up?
- How should those freed resources be redeployed?
- Are there contractual obligations that constrain the timeline?

**Recommended Sunset Timeline**:
- Announcement to customers: [When]
- Last sale / new sign-up cutoff: [When]
- End of delivery / support: [When]
- Total wind-down period: [Duration]

**Communication Approach**:
- How to frame the change positively to customers.
- Key messaging points.
- Who should deliver the communication.

**Risks of Sunsetting**:
- [Risk 1 and mitigation]
- [Risk 2 and mitigation]

**Risks of NOT Sunsetting**:
- [What happens if the business keeps this offering]
## SUNSET_PLAN_END

---

If NO offerings warrant sunsetting, state that clearly and explain why
each offering justifies its continued place in the portfolio.

Finally, provide a **Portfolio Health Summary**:
1. Overall portfolio efficiency (revenue per offering, profit per offering).
2. Whether the portfolio is too broad or appropriately focused.
3. Opportunities to simplify without losing revenue.
4. Recommendations for ongoing portfolio review cadence and criteria.

---

BUSINESS CONTEXT:
{context}
"""
