"""Lifecycle Stage Classifier Skill.

Tags each product or service as Introduction, Growth, Maturity, or Decline
based on quantitative and qualitative signals, and recommends the appropriate
strategic posture for each stage.
"""

from __future__ import annotations


class LifecycleStageClassifier:
    """Classifies every offering by product lifecycle stage with strategic guidance."""

    SKILL_NAME = "lifecycle_stage_classifier"

    STAGES = ["introduction", "growth", "maturity", "decline"]

    STRATEGIC_POSTURES = {
        "introduction": "invest",
        "growth": "invest / scale",
        "maturity": "maintain / harvest",
        "decline": "harvest / divest",
    }

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for lifecycle classification.

        Args:
            context: Formatted business and financial profile text from the
                     agent, including offerings and revenue data.

        Returns:
            A prompt string instructing the LLM to classify each offering
            by lifecycle stage and recommend strategy.
        """
        return f"""\
Analyze each product and service offering described below and classify it into
the appropriate **Product / Service Lifecycle Stage**. Use all available
quantitative and qualitative signals.

---

### LIFECYCLE STAGES AND SIGNALS

**1. Introduction**
Signals that an offering is in the Introduction stage:
- Recently launched (typically < 12 months in market).
- Revenue is small or negligible relative to the portfolio.
- Customer base is still being built; early adopters only.
- High customer acquisition cost; marketing-heavy.
- Frequent iteration and product changes.
- Market awareness is still being established.
*Strategic posture*: Invest aggressively to validate PMF and build awareness.

**2. Growth**
Signals that an offering is in the Growth stage:
- Revenue is growing quarter-over-quarter or year-over-year.
- Customer acquisition is accelerating; referral and organic channels kicking in.
- Repeat purchases and expansions increasing.
- Competitors beginning to enter or intensify.
- Operational challenges from scaling demand.
- Unit economics improving as scale builds.
*Strategic posture*: Invest to capture market share; scale operations.

**3. Maturity**
Signals that an offering is in the Maturity stage:
- Revenue is stable or growing slowly.
- Market is well-established; most target customers are aware.
- Customer base is stable; growth mainly from switching or upselling.
- Competition is intense; price sensitivity increasing.
- Margins are optimised; incremental improvements only.
- Focus shifts to retention and efficiency over acquisition.
*Strategic posture*: Maintain position; optimise margins; defend share.

**4. Decline**
Signals that an offering is in the Decline stage:
- Revenue is flat-to-declining for two or more consecutive periods.
- Customer churn exceeds new acquisition.
- Market demand is shrinking (substitutes, technology shifts, trend changes).
- Margins are eroding; cost-to-serve rising relative to revenue.
- Internal investment and attention being diverted elsewhere.
- Strategic relevance to the overall portfolio is diminishing.
*Strategic posture*: Harvest remaining value or divest; redirect resources.

---

### OUTPUT FORMAT

For each offering, produce a block structured exactly as follows:

## LIFECYCLE_START
**Offering**: [Name of the offering]
**Type**: [Product / Service / Hybrid]
**Classified Stage**: [Introduction / Growth / Maturity / Decline]
**Confidence**: [High / Medium / Low] -- based on data availability.

**Supporting Evidence**:
- [Signal 1 and how it maps to the classified stage]
- [Signal 2]
- [Signal 3]
- [Signal 4 if available]

**Counter-Signals** (if any):
- [Any evidence that might suggest a different stage, and why you still
  classified it as you did]

**Recommended Strategic Posture**: [Invest / Scale / Maintain / Harvest / Divest]
**Key Actions for This Stage**:
1. [Action 1 appropriate for this lifecycle stage]
2. [Action 2]
3. [Action 3]

**Transition Outlook**: [When and under what conditions this offering is likely
to transition to the next stage, and what to watch for]
## LIFECYCLE_END

---

After classifying all offerings, provide a **Portfolio Lifecycle Summary**:

1. **Stage Distribution** -- How many offerings are in each stage and what
   this distribution implies for portfolio balance. A healthy portfolio
   typically has offerings across multiple stages.
2. **Pipeline Health** -- Is there enough in Introduction/Growth to replace
   revenue from Maturity/Decline offerings over time?
3. **Resource Allocation** -- Are resources (time, budget, attention) aligned
   with the lifecycle stages, or is the business over-investing in declining
   offerings and under-investing in growth opportunities?
4. **Transition Watch List** -- Which offerings are closest to transitioning
   to a new stage, and what should the business monitor?
5. **Strategic Recommendations** -- 2-3 actions to improve portfolio lifecycle
   balance.

Be specific and evidence-based. If data is limited, state your assumptions
explicitly.

---

BUSINESS CONTEXT:
{context}
"""
