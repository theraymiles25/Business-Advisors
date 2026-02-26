"""Messaging Builder Skill.

Crafts positioning statements, elevator pitches, taglines, and a full
messaging matrix tailored to each customer segment.
"""

from __future__ import annotations


class MessagingBuilder:
    """Builds positioning statements, pitches, and segment-specific messaging."""

    SKILL_NAME = "messaging_builder"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for messaging and positioning work.

        Args:
            context: Formatted business and financial profile text
                from the agent.

        Returns:
            A prompt string instructing the LLM to produce a full
            messaging framework.
        """
        return f"""\
Analyze the following business information and produce a comprehensive
**Messaging & Positioning Framework**. Every message should be grounded
in the business's actual value proposition, competitive landscape, and
customer segments.

---

## POSITIONING_STATEMENT

Craft a primary positioning statement using this structure:
"For [target audience] who [need/pain], [business name] is the
[category] that [key benefit] because [reason to believe]."

Provide:
1. The complete positioning statement.
2. A breakdown of each component with the reasoning behind it.
3. Two alternative positioning angles for testing.

---

## ELEVATOR_PITCH

Create three elevator pitch versions:
1. **15-Second Pitch** -- The ultra-concise version for casual
   introductions. One or two sentences max.
2. **30-Second Pitch** -- The standard networking version. Covers the
   problem, solution, and differentiator.
3. **60-Second Pitch** -- The expanded version for serious prospects.
   Adds proof points and a call to action.

For each: provide the pitch text, the setting where it works best, and
a tip for delivery.

---

## TAGLINE_OPTIONS

Generate 5 tagline options organized by strategic angle:
1. **Benefit-Led** -- Focuses on the primary customer outcome.
2. **Problem-Led** -- Calls out the pain point.
3. **Differentiation-Led** -- Highlights what makes the business unique.
4. **Aspirational** -- Taps into the customer's desired future state.
5. **Category-Defining** -- Positions the business as a new category.

For each tagline: the text, the strategic rationale, and the best use
case (website hero, ad headline, email subject, social bio, etc.).

---

## MESSAGING_MATRIX

For EACH identified customer segment, provide:

1. **Segment Name**
2. **Primary Pain Point** -- The #1 problem this segment faces.
3. **Key Message** -- The single most compelling message for this
   segment (1-2 sentences).
4. **Supporting Messages** -- 3 secondary messages that reinforce the
   key message.
5. **Proof Points** -- 2-3 concrete evidence items (stats, case
   studies, testimonials, certifications, awards) that support the
   message. If none exist yet, recommend what to create.
6. **Objection Handling** -- The top 3 objections this segment is
   likely to raise and the recommended response for each.
7. **Emotional Trigger** -- The emotional driver that motivates this
   segment (fear, aspiration, frustration, trust, belonging, etc.)
   and how to activate it ethically.
8. **Tone & Voice** -- The communication style that resonates with
   this segment (formal, conversational, authoritative, empathetic,
   energetic, etc.).
9. **Preferred Channels** -- Where this segment is most receptive to
   receiving the message.

---

## COMPETITIVE_DIFFERENTIATION

1. **vs. Direct Competitors** -- For each known competitor (or
   competitor type), provide a "When they say X, we say Y" framework.
2. **vs. Status Quo** -- Messaging for prospects who are "doing nothing"
   or handling the problem internally.
3. **vs. Alternative Solutions** -- Messaging for prospects considering
   a fundamentally different approach.
4. **Unique Value Summary** -- A single paragraph that captures why
   this business wins, suitable for an "About Us" or "Why Us" page.

---

## MESSAGING_GUIDELINES

1. **Words to Use** -- 10-15 keywords and phrases that should appear
   consistently across all marketing materials.
2. **Words to Avoid** -- 5-10 words or phrases that undermine the
   brand or confuse the message.
3. **Brand Voice Attributes** -- 3-5 adjectives that define the brand
   voice (e.g., "confident but not arrogant, warm but not casual").
4. **Messaging Do's and Don'ts** -- 5 rules for maintaining consistent
   messaging across team members and channels.

Format your response with clear markdown headers using ## markers.

---

BUSINESS CONTEXT:
{context}
"""
