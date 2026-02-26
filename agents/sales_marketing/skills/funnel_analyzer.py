"""Funnel Analyzer Skill.

Maps sales funnel stages, identifies drop-off points, estimates conversion
rates, and recommends stage-specific improvements.
"""

from __future__ import annotations


class FunnelAnalyzer:
    """Analyzes and optimizes each stage of the sales funnel."""

    SKILL_NAME = "funnel_analyzer"

    # Standard funnel stages used for consistent analysis.
    FUNNEL_STAGES = [
        "Awareness",
        "Interest",
        "Consideration",
        "Intent",
        "Evaluation",
        "Purchase",
        "Retention",
        "Advocacy",
    ]

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for sales funnel analysis.

        Args:
            context: Formatted business and financial profile text
                from the agent.

        Returns:
            A prompt string that instructs the LLM to produce a structured
            funnel breakdown with drop-off analysis.
        """
        stages_list = "\n".join(
            f"   {i}. {stage}" for i, stage in enumerate(self.FUNNEL_STAGES, 1)
        )

        return f"""\
Analyze the following business information and produce a comprehensive
**Sales Funnel Analysis**. Map the business's current (or most likely)
sales funnel across these standard stages:

{stages_list}

For EACH stage, provide:

## FUNNEL_STAGE_ASSESSMENT

1. **Stage Name**
2. **Current State** -- Rate as: Strong | Adequate | Weak | Missing.
   Explain your rating in 1-2 sentences.
3. **Estimated Conversion Rate** -- Provide a percentage estimate based
   on industry benchmarks and any available data. If no data exists,
   state the benchmark range for this industry and business model.
4. **Key Drop-Off Factors** -- List the most likely reasons prospects
   leave at this stage. Be specific to this business, not generic.
5. **Current Tactics** -- What the business appears to be doing (or
   likely doing) at this stage, inferred from the context.
6. **Recommended Improvements** -- 2-3 specific, actionable tactics to
   improve conversion at this stage. Include tool/platform suggestions
   where relevant.
7. **Priority Level** -- Critical | High | Medium | Low, based on the
   expected revenue impact of fixing this stage.

---

After analyzing all stages, provide:

## FUNNEL_SUMMARY

1. **Overall Funnel Health** -- A 1-10 rating with justification.
2. **Biggest Leak** -- The single stage where the most revenue is lost
   and why.
3. **Highest-ROI Fix** -- The one improvement that would have the
   greatest impact on total funnel throughput.
4. **Funnel Type Assessment** -- Is this a traditional sales funnel,
   flywheel, product-led growth loop, or hybrid? Recommend the optimal
   model for this business.
5. **Conversion Rate Benchmarks** -- A table comparing this business's
   estimated conversion rates against industry averages for each stage.
6. **Revenue Impact Model** -- Estimate the revenue impact of improving
   the weakest stage conversion rate by 10%, 25%, and 50%.

Format your response with clear markdown headers using ## markers.

---

BUSINESS CONTEXT:
{context}
"""
