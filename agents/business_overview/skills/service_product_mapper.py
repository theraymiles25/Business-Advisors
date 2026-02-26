"""Service & Product Mapper Skill.

Separates and categorizes every business offering into services vs products,
then maps pricing model, delivery method, and target customer for each.
"""

from __future__ import annotations


class ServiceProductMapper:
    """Categorizes and maps all business offerings with detailed attributes."""

    SKILL_NAME = "service_product_mapper"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for separating and mapping offerings.

        Args:
            context: Formatted business profile text from the agent.

        Returns:
            A prompt string that instructs the LLM to produce a structured
            offerings breakdown.
        """
        return f"""\
Analyze the following business information and produce a comprehensive
offerings breakdown. Separate every offering into **Services** and **Products**
(use **Hybrid** only when an offering genuinely blends both).

For EACH offering, provide:

1. **Name** -- the offering as stated or reasonably inferred.
2. **Type** -- Service | Product | Hybrid.
3. **Description** -- one-to-two sentence summary of what it delivers.
4. **Pricing Model** -- e.g., hourly, project-based, retainer, subscription,
   one-time purchase, usage-based, freemium, tiered, custom quote, etc.
   If unknown, state "Not specified" and suggest the most likely model.
5. **Delivery Method** -- how the offering reaches the customer (e.g.,
   in-person, remote/virtual, SaaS, physical shipment, digital download,
   self-service portal, on-site, marketplace).
6. **Target Customer** -- the primary buyer persona or segment for this
   specific offering. Be concrete (e.g., "Series-A SaaS founders with
   5-20 employees" rather than just "startups").
7. **Lifecycle Stage** -- Introduction | Growth | Maturity | Decline.
   Infer from context clues if not stated.
8. **Revenue Contribution** -- estimated percentage of total revenue.
   If unknown, provide a directional ranking (primary / secondary / minor).
9. **Cross-sell / Upsell Relationships** -- which other offerings naturally
   pair with this one.

After listing every offering, add a brief **Portfolio Assessment** that covers:
- Balance between services and products.
- Revenue concentration risk (too dependent on one offering?).
- Gaps or natural adjacencies the business could explore.
- Recommendations for offering lifecycle management.

Format your response with clear markdown headers so it can be parsed
programmatically.

---

BUSINESS CONTEXT:
{context}
"""
