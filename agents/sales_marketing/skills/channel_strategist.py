"""Channel Strategist Skill.

Evaluates marketing channels with cost-effectiveness ranking, ROI
projections, and resource allocation recommendations tailored to the
business's budget and maturity.
"""

from __future__ import annotations


class ChannelStrategist:
    """Evaluates and ranks marketing channels by cost-effectiveness and fit."""

    SKILL_NAME = "channel_strategist"

    # Canonical list of channels to evaluate.
    CHANNELS = [
        "Organic Search (SEO)",
        "Paid Search (SEM / PPC)",
        "Social Media (Organic)",
        "Social Media (Paid)",
        "Email Marketing",
        "Content Marketing (Blog, Video, Podcast)",
        "Referral / Word-of-Mouth",
        "Strategic Partnerships / Co-marketing",
        "Outbound Sales (Cold Outreach)",
        "Events / Webinars / Trade Shows",
        "PR / Media Relations",
        "Direct Mail / Physical Marketing",
    ]

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for marketing channel evaluation.

        Args:
            context: Formatted business and financial profile text
                from the agent.

        Returns:
            A prompt string instructing the LLM to evaluate each channel
            and produce a cost-effectiveness ranking.
        """
        channels_list = "\n".join(
            f"   {i}. {ch}" for i, ch in enumerate(self.CHANNELS, 1)
        )

        return f"""\
Analyze the following business information and produce a comprehensive
**Marketing Channel Strategy**. Evaluate each channel listed below for
this specific business, considering its industry, budget, team size,
customer segments, and growth stage.

Channels to evaluate:
{channels_list}

---

## CHANNEL_EVALUATIONS

For EACH channel, provide:

1. **Channel Name**
2. **Effectiveness Score** -- Rate 1-5 (1 = poor fit, 5 = excellent fit)
   for this specific business. Justify the score.
3. **Current Usage** -- Assess whether the business appears to be using
   this channel: Active | Underutilized | Not Used. Explain.
4. **Recommended Priority** -- Primary | Secondary | Experimental |
   Not Recommended. Explain why.
5. **Estimated Monthly Cost Range** -- Provide a realistic dollar range
   (e.g., "$500-$1,500/mo") factoring in tools, ad spend, and labor.
6. **Expected ROI Timeline** -- How long before this channel delivers
   measurable ROI (e.g., "3-6 months for organic, immediate for paid").
7. **Key Tactics** -- 3-5 specific tactical recommendations for this
   channel. Name tools, platforms, formats, and cadences.
8. **Key Risks** -- 1-2 risks or pitfalls specific to this channel for
   this business.
9. **Success Metrics** -- 2-3 KPIs to track channel performance.

---

## CHANNEL_RANKING

After evaluating all channels, provide:

1. **Cost-Effectiveness Ranking** -- Rank all channels from most to
   least cost-effective for this business. Present as a numbered table
   with columns: Rank, Channel, Effectiveness Score, Monthly Cost,
   ROI Timeline, Priority.
2. **Recommended Channel Mix** -- The ideal combination of 3-5 primary
   and secondary channels, with the rationale for the mix.
3. **Budget Allocation** -- If the business has a known marketing budget,
   show the recommended percentage split across the top channels.
   If no budget is specified, provide allocation for three scenarios:
   - Bootstrapped ($0-$500/mo)
   - Growth-stage ($500-$5,000/mo)
   - Scaling ($5,000-$25,000/mo)
4. **Channel Synergies** -- Identify 2-3 channel combinations that
   amplify each other (e.g., content marketing + SEO + email).
5. **Channels to Avoid** -- Any channels that are likely to waste
   resources for this business and why.

Format your response with clear markdown headers using ## markers.

---

BUSINESS CONTEXT:
{context}
"""
