"""Packaging Strategist Skill.

Designs how to bundle, tier, and package offerings for different customer
segments to maximise average deal size, improve retention, simplify the
buying decision, and create clear upgrade paths.
"""

from __future__ import annotations


class PackagingStrategist:
    """Designs bundling, tiering, and packaging strategies for the offering portfolio."""

    SKILL_NAME = "packaging_strategist"

    PACKAGING_LEVERS = [
        "tiering",          # Good / Better / Best
        "bundling",         # Combining offerings at a discount
        "segment_packaging",# Different packages per segment
        "value_metric",     # What the price is anchored to
        "add_ons",          # Optional extras on top of packages
        "migration_paths",  # How customers upgrade over time
    ]

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for packaging strategy design.

        Args:
            context: Formatted business and financial profile text from the
                     agent, including offerings, pricing, segments, and
                     financial data.

        Returns:
            A prompt string instructing the LLM to design a comprehensive
            packaging and bundling strategy.
        """
        return f"""\
Analyze the business's current offerings, customer segments, and pricing
approach described below, then design a comprehensive **Packaging &
Bundling Strategy** that maximises revenue, improves customer experience,
and creates clear upgrade paths.

---

### PACKAGING PRINCIPLES

Apply these proven principles:

1. **Good-Better-Best (GBB) Tiering**: Most businesses benefit from 2-4
   tiers that guide customers toward the optimal choice while capturing
   both price-sensitive and premium buyers.
2. **Anchor Pricing**: The highest tier sets a psychological anchor that
   makes the middle tier feel like a great deal.
3. **Decoy Effect**: One tier should exist partly to make another tier
   more attractive by comparison.
4. **Value Metric Alignment**: Price should scale with the value the
   customer receives (e.g., number of users, revenue managed, projects).
5. **Bundle Discount vs. A-La-Carte Premium**: Bundles should be priced
   at 15-30% less than buying items separately, creating clear incentive.
6. **Simplicity**: Customers should be able to understand and compare
   packages in under 60 seconds.

---

### ANALYSIS REQUIRED

**Current State Assessment**:
- How are offerings currently priced and packaged?
- What is the current average deal size?
- Are there natural clusters of offerings that customers buy together?
- Where are customers confused about what to buy?
- Where is the business leaving money on the table (under-charging,
  under-selling, or missing upsell opportunities)?

**Segment Needs Analysis**:
- What are the distinct customer segments and their budget levels?
- What does each segment value most?
- Where do segment needs diverge (justifying different packages)?

---

### OUTPUT FORMAT

## PACKAGING_CURRENT_STATE
[Assessment of the current packaging approach, including strengths and gaps]

## PACKAGING_TIERING
Design a tiered offering structure:

### Tier 1: [Name -- e.g., "Starter" / "Essential" / "Foundation"]
- **Target segment**: [Who this tier is for]
- **Included offerings / features**:
  - [Item 1]
  - [Item 2]
  - [Item 3]
- **Price point**: [Recommended price or price range]
- **Value metric**: [What the price is based on]
- **Strategic role**: [Why this tier exists -- e.g., entry point, lead gen]
- **Margin expectation**: [Target margin for this tier]

### Tier 2: [Name -- e.g., "Professional" / "Growth" / "Plus"]
- **Target segment**: [Who this tier is for]
- **Included offerings / features**:
  - [Everything in Tier 1 plus...]
  - [Additional item 1]
  - [Additional item 2]
- **Price point**: [Recommended price or price range]
- **Value metric**: [What the price is based on]
- **Strategic role**: [The "sweet spot" tier most customers should land on]
- **Margin expectation**: [Target margin for this tier]

### Tier 3: [Name -- e.g., "Enterprise" / "Premium" / "Complete"]
- **Target segment**: [Who this tier is for]
- **Included offerings / features**:
  - [Everything in Tier 2 plus...]
  - [Premium item 1]
  - [Premium item 2]
- **Price point**: [Recommended price or price range]
- **Value metric**: [What the price is based on]
- **Strategic role**: [Anchor tier and/or high-touch enterprise offer]
- **Margin expectation**: [Target margin for this tier]

[Add Tier 4 only if the business warrants it]

## PACKAGING_BUNDLES
Define 2-4 bundles that combine offerings for specific use cases:

### Bundle: [Name]
- **Included items**: [List the specific offerings bundled]
- **Target use case**: [What job or outcome this bundle serves]
- **Individual price total**: $[Sum of buying items separately]
- **Bundle price**: $[Discounted price]
- **Savings message**: "[X]% savings vs. buying separately"
- **Why it works**: [Why these items naturally go together]

[Repeat for each bundle]

## PACKAGING_SEGMENT
Segment-specific packaging recommendations:

For each major customer segment:
- **Segment**: [Name]
- **Recommended package**: [Which tier or bundle fits best]
- **Customisation**: [Any segment-specific adjustments]
- **Messaging angle**: [How to position the package for this segment]
- **Typical entry point**: [How this segment usually starts buying]

## PACKAGING_ADD_ONS
Optional add-ons available on top of any tier:
- [Add-on 1]: [Description] -- $[Price]
- [Add-on 2]: [Description] -- $[Price]
- [Add-on 3]: [Description] -- $[Price]

## PACKAGING_MIGRATION_PATHS
How customers move between tiers and packages over time:

- **Tier 1 -> Tier 2 trigger**: [What signals a customer is ready to upgrade]
- **Tier 2 -> Tier 3 trigger**: [What signals justify the premium tier]
- **Upgrade incentives**: [Time-limited offers, loyalty discounts, etc.]
- **Downgrade handling**: [How to retain customers who want to step down]
- **Cross-sell sequences**: [Which add-ons to suggest at which point]

## PACKAGING_IMPACT
Expected impact of the recommended packaging strategy:

| Metric                        | Current (Est.)  | Projected       |
|-------------------------------|-----------------|-----------------|
| Average deal size             | $[Current]      | $[Projected]    |
| Upsell rate                   | [Current]%      | [Projected]%    |
| Customer retention            | [Current]%      | [Projected]%    |
| Revenue per customer          | $[Current]      | $[Projected]    |
| Portfolio complexity          | [Current items] | [Projected items]|

---

Conclude with **Implementation Recommendations**:
1. Priority actions to implement the new packaging (sequenced).
2. What to test first (A/B test or pilot before full rollout).
3. How to communicate changes to existing customers.
4. Sales enablement needs (updated pricing sheets, talk tracks, etc.).
5. Timeline from design to launch.

Be specific to the business's context. Avoid generic tiering that does
not reflect the actual offerings and customer segments.

---

BUSINESS CONTEXT:
{context}
"""
