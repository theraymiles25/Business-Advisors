"""Product-Market Fit Scorer Skill.

Scores each offering in the portfolio across four dimensions -- demand signal,
customer satisfaction, competitive position, and margin health -- then computes
a weighted composite score to classify product-market fit strength.
"""

from __future__ import annotations


class ProductMarketFitScorer:
    """Scores every offering on demand, satisfaction, competition, and margin."""

    SKILL_NAME = "product_market_fit_scorer"

    # Composite weighting aligns with standard PMF assessment frameworks.
    WEIGHTS = {
        "demand": 0.30,
        "satisfaction": 0.30,
        "competition": 0.20,
        "margin": 0.20,
    }

    CLASSIFICATION_THRESHOLDS = {
        "strong_fit": 7.5,
        "moderate_fit": 5.0,
    }

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for scoring product-market fit.

        Args:
            context: Formatted business and financial profile text from the
                     agent, including the full list of offerings.

        Returns:
            A prompt string instructing the LLM to produce a scored PMF
            assessment for every offering.
        """
        return f"""\
Analyze each product and service offering described in the business context
below and score its **Product-Market Fit** across four dimensions.

---

### SCORING DIMENSIONS

For EACH offering, assign a score from **1 (very weak) to 10 (exceptional)**
on these four dimensions, and provide a 1-2 sentence justification for each
score:

1. **Demand Signal** (weight: 30%)
   Evaluate evidence of genuine market pull for this offering:
   - Inbound inquiry volume and trend.
   - Repeat purchase / rebuy rate.
   - Organic growth without heavy sales effort.
   - Waitlist or backlog indicators.
   - Market size and growth trajectory for this category.
   *Score 1-3*: Minimal demand; offering requires heavy push selling.
   *Score 4-6*: Moderate demand; some organic interest but inconsistent.
   *Score 7-10*: Strong pull; customers actively seek this offering.

2. **Customer Satisfaction** (weight: 30%)
   Evaluate how well the offering meets customer expectations:
   - Retention and renewal rates for this specific offering.
   - Referral frequency and word-of-mouth strength.
   - NPS or satisfaction indicators (inferred if not stated).
   - Complaint or support burden.
   - Expansion revenue from existing customers.
   *Score 1-3*: Frequent complaints; high churn on this offering.
   *Score 4-6*: Acceptable satisfaction; some churn and mixed feedback.
   *Score 7-10*: Delighted customers; strong retention and referrals.

3. **Competitive Position** (weight: 20%)
   Evaluate the offering's standing relative to alternatives:
   - Differentiation from competitors and substitutes.
   - Pricing power (ability to charge a premium without losing customers).
   - Barriers to entry / defensibility.
   - Risk of disruption or commoditisation.
   *Score 1-3*: Easily substituted; no meaningful differentiation.
   *Score 4-6*: Some differentiation but limited pricing power.
   *Score 7-10*: Clear competitive moat; strong brand or IP protection.

4. **Margin Health** (weight: 20%)
   Evaluate the financial viability of delivering this offering:
   - Gross margin relative to industry benchmarks.
   - Pricing sustainability (room to maintain or grow price).
   - Cost-to-serve efficiency.
   - Scalability of the delivery model.
   *Score 1-3*: Thin or negative margins; unsustainable unit economics.
   *Score 4-6*: Adequate margins but room for improvement.
   *Score 7-10*: Healthy margins with room for scale efficiencies.

---

### OUTPUT FORMAT

For each offering, produce a block structured exactly as follows:

## PMF_SCORE_START
**Offering**: [Name of the offering]
**Type**: [Product / Service / Hybrid]

| Dimension            | Score | Justification                           |
|----------------------|-------|-----------------------------------------|
| Demand Signal        | X/10  | [1-2 sentence justification]            |
| Customer Satisfaction| X/10  | [1-2 sentence justification]            |
| Competitive Position | X/10  | [1-2 sentence justification]            |
| Margin Health        | X/10  | [1-2 sentence justification]            |

**Composite PMF Score**: X.X / 10
*(Calculated as: Demand x 0.30 + Satisfaction x 0.30 + Competition x 0.20 + Margin x 0.20)*

**Classification**: [Strong Fit / Moderate Fit / Weak Fit]
*(Strong Fit >= 7.5 | Moderate Fit >= 5.0 | Weak Fit < 5.0)*

**Key Insight**: [One sentence on the most important implication of this score]
## PMF_SCORE_END

---

After scoring all offerings, provide a **Portfolio PMF Summary** that includes:

1. **Portfolio Average Score** -- the average composite score across all
   offerings and what it signals about overall portfolio health.
2. **Strongest Offering** -- which offering has the highest PMF and why it
   should be protected and invested in.
3. **Weakest Offering** -- which offering has the lowest PMF and what
   decision it demands (fix, pivot, or sunset).
4. **Biggest Opportunity** -- where improving one dimension by 2+ points
   would have the greatest impact on the business.
5. **Recommended Actions** -- 2-3 specific actions based on the scores.

If data is insufficient to score a dimension precisely, state your assumption
and use your best inference from the available context.

---

BUSINESS CONTEXT:
{context}
"""
