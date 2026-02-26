"""Pricing Model Analyzer Skill.

Evaluates the business's current pricing approach against a comprehensive set
of alternative pricing models, providing a fit assessment, migration roadmap,
and expected financial impact for each viable option.
"""

from __future__ import annotations


class PricingModelAnalyzer:
    """Evaluates current pricing against viable alternative models."""

    SKILL_NAME = "pricing_model_analyzer"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for pricing model analysis.

        Args:
            context: Formatted business and financial profile text from the
                     agent.

        Returns:
            A prompt string instructing the LLM to evaluate pricing models.
        """
        return f"""\
Analyze the following business information and produce a comprehensive
**Pricing Model Analysis**. Evaluate the current pricing approach, then
assess each alternative model for strategic fit.

---

## CURRENT_PRICING_ASSESSMENT

1. **Current Model** -- describe the pricing structure in use today
   (e.g., hourly billing, flat project fee, monthly retainer, per-seat
   subscription, custom quote).
2. **Pricing Metric** -- what unit does the customer pay for? (hour, seat,
   transaction, project, outcome, usage unit, etc.)
3. **Price Points** -- known or inferred price ranges.
4. **Strengths of Current Model** -- what is working well.
5. **Weaknesses of Current Model** -- friction, revenue leakage, or
   misalignment with value delivered.
6. **Competitive Positioning** -- is the business priced above, at, or
   below market? With what justification?
7. **Price Sensitivity** -- how sensitive are current customers to price
   changes? Low / Medium / High, with reasoning.

---

## ALTERNATIVE_MODEL_EVALUATION

For EACH of the following pricing models, provide a structured assessment.
Skip models that are clearly irrelevant to this business (state why in
one sentence), and go deep on the 3-4 most promising alternatives.

### Models to Evaluate:

1. **Subscription / SaaS** -- fixed recurring fee (monthly or annual).
2. **Tiered Pricing** -- multiple packages at different price points
   (e.g., Basic / Pro / Enterprise).
3. **Freemium** -- free tier with paid upgrades.
4. **Usage-Based / Pay-As-You-Go** -- charges scale with consumption.
5. **Value-Based Pricing** -- price tied to measurable customer outcomes
   or value delivered.
6. **Bundling** -- combining multiple products or services into packages.
7. **Retainer / Managed Service** -- ongoing access for a flat monthly fee.
8. **Licensing / Royalty** -- one-time or recurring fee for IP access.
9. **Performance / Success Fee** -- compensation linked to results.
10. **Hybrid** -- combining two or more of the above.

For each promising model, provide:

- **Fit Score** (1-10) -- how well does this model align with the
  business's offerings, delivery model, and customer expectations?
- **Revenue Impact** -- estimated change in annual revenue if adopted.
  State assumptions.
- **Margin Impact** -- how would this model affect gross and net margins?
- **Cash Flow Impact** -- would cash flow predictability improve or worsen?
- **Customer Impact** -- how would customers react? Adoption friction?
- **Competitive Advantage** -- would this differentiate from competitors?
- **Implementation Complexity** -- Easy / Moderate / Complex, with key
  milestones required.
- **Transition Risk** -- what could go wrong during migration?
- **Best Suited For** -- which offerings or segments should adopt first?

---

## PRICING_RECOMMENDATION

1. **Primary Recommendation** -- the single best pricing model (or hybrid)
   with detailed justification.
2. **Migration Roadmap** -- phased plan for transitioning:
   - Phase 1: Quick-win pricing adjustments (0-30 days)
   - Phase 2: Model pilot with select customers (1-3 months)
   - Phase 3: Full rollout and optimization (3-6 months)
3. **Grandfathering Strategy** -- how to handle existing customers.
4. **Pricing Experiments to Run** -- A/B tests or pilots to validate
   assumptions before full commitment.
5. **Revenue Uplift Estimate** -- expected change in MRR/ARR over
   6 and 12 months with confidence range.

---

## PRICING_OPTIMIZATION_TACTICS

Regardless of model changes, list 5-8 tactical pricing improvements the
business can implement immediately:
- Anchoring strategies
- Discount discipline
- Annual pre-pay incentives
- Price communication improvements
- Packaging and feature gating
- Upsell/cross-sell triggers tied to pricing tiers

---

BUSINESS CONTEXT:
{context}
"""
