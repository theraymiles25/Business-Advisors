"""Value Proposition Canvas Skill.

Maps what the business does, who it serves, why customers buy,
and what differentiates the business from alternatives.
"""

from __future__ import annotations


class ValuePropositionCanvas:
    """Constructs a full Value Proposition Canvas for the business."""

    SKILL_NAME = "value_proposition_canvas"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for building the Value Proposition Canvas.

        Args:
            context: Formatted business profile text from the agent.

        Returns:
            A prompt string instructing the LLM to fill out both sides of the
            Value Proposition Canvas.
        """
        return f"""\
Using the business information below, construct a detailed
**Value Proposition Canvas** covering both halves: the Customer Profile
and the Value Map.

---

### CUSTOMER PROFILE (right side of the canvas)

For EACH major customer segment identified, provide:

1. **Customer Jobs**
   - Functional jobs (tasks they are trying to complete).
   - Social jobs (how they want to be perceived).
   - Emotional jobs (feelings they seek or avoid).
   - Supporting jobs (roles in the buying process -- buyer, decision-maker,
     end-user, influencer).

2. **Pains**
   - Undesired outcomes, problems, or risks the customer faces.
   - Obstacles preventing them from completing their jobs.
   - Rank pains by severity (critical / moderate / minor).

3. **Gains**
   - Required gains (minimum expectations).
   - Expected gains (standard expectations based on alternatives).
   - Desired gains (things they would love but do not expect).
   - Unexpected gains (beyond their imagination -- delight factors).

---

### VALUE MAP (left side of the canvas)

1. **Products & Services**
   - List of offerings that address the customer jobs above.
   - Classify each as: physical / digital / intangible / financial.

2. **Pain Relievers**
   - How each offering specifically alleviates one or more customer pains.
   - Map each pain reliever back to the pain it addresses.

3. **Gain Creators**
   - How each offering produces customer gains.
   - Map each gain creator back to the gain it enables.

---

### FIT ASSESSMENT

After completing both sides, evaluate:

1. **Problem-Solution Fit** -- Do the offerings address the most critical
   customer jobs and pains? Rate as Strong / Moderate / Weak and explain.
2. **Differentiation** -- What makes this value proposition distinct from
   competitors or substitutes? Identify the primary differentiator.
3. **Gaps** -- Which significant customer pains or gains are NOT addressed
   by the current offerings?
4. **Messaging Alignment** -- Does the stated value proposition (if any)
   accurately reflect the real value delivered? Suggest improvements.

Format your response with clear markdown headers and sub-headers.

---

BUSINESS CONTEXT:
{context}
"""
