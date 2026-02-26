"""Revenue Stream Mapper Skill.

Maps every current revenue source with its contribution percentage, margin
profile, growth trend, and risk characteristics to give a complete picture
of how the business earns money today.
"""

from __future__ import annotations


class RevenueStreamMapper:
    """Maps all current revenue sources with detailed financial attributes."""

    SKILL_NAME = "revenue_stream_mapper"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for mapping revenue streams.

        Args:
            context: Formatted business and financial profile text from the
                     agent.

        Returns:
            A prompt string instructing the LLM to produce a structured
            revenue stream breakdown.
        """
        return f"""\
Analyze the following business information and produce a comprehensive
**Revenue Stream Map**. Identify every source of revenue -- both explicit
and implied -- and provide a detailed profile for each.

---

## REVENUE_STREAM_INVENTORY

For EACH revenue stream, provide:

1. **Stream Name** -- a clear, descriptive label.
2. **Description** -- one-to-two sentence explanation of how this stream
   generates revenue.
3. **Revenue Model Type** -- classify as one or more of: recurring /
   one-time / project-based / transaction-based / usage-based / licensing /
   commission / affiliate / ad-supported / hybrid.
4. **Associated Offering** -- which product or service drives this stream.
5. **Customer Segment** -- the primary buyer or segment that pays into it.
6. **Estimated Contribution %** -- share of total revenue (must sum to 100%).
   If unknown, provide a directional ranking (primary / secondary / minor).
7. **Growth Trend** -- Growing / Stable / Declining. Support with evidence
   or reasoning.
8. **Margin Profile** -- High (>60%) / Medium (30-60%) / Low (<30%).
   Explain the primary cost drivers that determine this margin.
9. **Recurring vs. One-Time** -- percentage of this stream that is
   contractually recurring or highly predictable.
10. **Dependency Risk** -- any concentration risk, platform dependency,
    regulatory exposure, or single-customer reliance.

---

## REVENUE_STREAM_SUMMARY_TABLE

Present a summary table with columns:
| Stream | Type | Contribution % | Growth | Margin | Recurring % | Risk Level |

---

## REVENUE_HEALTH_ASSESSMENT

After mapping all streams, provide:

1. **Overall Revenue Health Score** (1-10) with justification.
2. **Concentration Risk** -- is the business over-reliant on a single stream
   or customer? Quantify with a Herfindahl-style concentration index if
   possible.
3. **Predictability Score** (1-10) -- how much revenue is contractually
   recurring or highly forecastable?
4. **Growth Momentum** -- net assessment of whether total revenue is
   accelerating, steady, or decelerating.
5. **Margin Quality** -- weighted average margin and whether the margin mix
   is improving or deteriorating.
6. **Key Vulnerabilities** -- top 3 risks to current revenue streams.
7. **Untapped Potential** -- streams that could be expanded or are
   under-monetized.

---

BUSINESS CONTEXT:
{context}
"""
