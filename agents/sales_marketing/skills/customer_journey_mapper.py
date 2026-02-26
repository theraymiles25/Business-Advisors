"""Customer Journey Mapper Skill.

Maps the full buyer journey from first touch to repeat purchase and
advocacy, identifying touchpoints, emotions, pain points, and marketing
opportunities at each stage.
"""

from __future__ import annotations


class CustomerJourneyMapper:
    """Maps the complete customer journey with touchpoints and opportunities."""

    SKILL_NAME = "customer_journey_mapper"

    # Standard journey stages.
    JOURNEY_STAGES = [
        "Trigger / Problem Recognition",
        "Initial Research",
        "Consideration / Shortlisting",
        "Evaluation / Demo / Trial",
        "Purchase Decision",
        "Onboarding / First Value",
        "Ongoing Usage / Expansion",
        "Advocacy / Referral",
    ]

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for customer journey mapping.

        Args:
            context: Formatted business and financial profile text
                from the agent.

        Returns:
            A prompt string instructing the LLM to map the full buyer
            journey with actionable detail at each stage.
        """
        stages_list = "\n".join(
            f"   {i}. {stage}" for i, stage in enumerate(self.JOURNEY_STAGES, 1)
        )

        return f"""\
Analyze the following business information and produce a comprehensive
**Customer Journey Map**. Map the full buyer experience from the initial
trigger through post-purchase advocacy.

Journey stages to map:
{stages_list}

---

## JOURNEY_MAP

For EACH stage, provide:

1. **Stage Name**
2. **Customer Mindset** -- What the customer is thinking and feeling
   at this stage. Include the key question they are trying to answer.
3. **Customer Actions** -- Specific behaviors the customer performs
   (e.g., "Googles 'best CRM for small business'", "Reads comparison
   blog posts", "Asks peers for recommendations").
4. **Touchpoints** -- Every channel or medium where the customer
   interacts with or encounters the business (website, social media,
   email, phone call, in-person, review sites, referral, ad, etc.).
5. **Emotions** -- The dominant emotional state (frustration, curiosity,
   excitement, anxiety, confidence, etc.) and its intensity (high /
   medium / low).
6. **Pain Points** -- Specific friction or obstacles the customer
   encounters at this stage that could cause them to drop off.
7. **Content Needs** -- What type of content the customer needs to move
   to the next stage (educational blog, comparison chart, case study,
   demo video, testimonial, pricing page, FAQ, etc.).
8. **Marketing Tactics** -- 2-3 specific tactics the business should
   deploy at this stage, with channel and format details.
9. **Key Metric** -- The primary metric to track success at this stage
   (e.g., "Website visits from organic search", "Demo booking rate",
   "Trial-to-paid conversion rate").
10. **Moment of Truth** -- The critical decision point or experience
    that determines whether the customer advances or drops off.

---

## JOURNEY_INSIGHTS

After mapping all stages, provide:

1. **Critical Path** -- The most common journey path for the primary
   customer segment, including typical timeline from trigger to
   purchase.
2. **Highest-Friction Points** -- The top 3 stages where customers
   are most likely to abandon the journey and why.
3. **Quick Wins** -- 3 specific improvements that would immediately
   reduce friction, with estimated effort and impact.
4. **Automation Opportunities** -- Where marketing automation, email
   sequences, chatbots, or retargeting can improve the journey
   without adding headcount.
5. **Personalization Opportunities** -- Where segment-specific
   experiences can be created to increase conversion.
6. **Gap Analysis** -- Stages where the business has no active
   presence or content and the cost of that gap.
7. **Journey Optimization Roadmap** -- A prioritized list of the
   top 5 journey improvements, each with: the stage, the improvement,
   expected impact on conversion, effort level, and timeline.

---

## SEGMENT_VARIATIONS

If the business has multiple customer segments, briefly note how the
journey differs for each segment. Focus on:
- Stages that vary significantly between segments.
- Segment-specific touchpoints or content needs.
- Different decision timelines or buying committee structures.

Format your response with clear markdown headers using ## markers.

---

BUSINESS CONTEXT:
{context}
"""
