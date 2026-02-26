"""Pricing Benchmarker Skill.

Maps competitor pricing models, tiers, and price points against the
client's current pricing to reveal positioning, under/over-pricing
risks, and packaging opportunities.
"""

from __future__ import annotations


class PricingBenchmarker:
    """Benchmarks the client's pricing against the competitive set.

    Analyses pricing models, tier structures, entry and premium price
    points, bundling/discounting practices, and the client's position
    on the price-value spectrum.  Output uses ``## SECTION_NAME``
    markers for downstream parsing.
    """

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for pricing benchmarking.

        Parameters
        ----------
        context:
            Pre-formatted string containing the business profile (with
            offerings and pricing), the financial profile, competitor
            profiles with any known pricing data, and prior-agent findings.

        Returns
        -------
        str
            The complete prompt to send to the LLM.
        """
        return (
            "You are a pricing strategist and competitive-intelligence "
            "analyst focused on pricing benchmarking.\n\n"
            "Using the context below, produce a thorough pricing benchmark "
            "that compares the client's pricing against competitors.\n\n"
            f"{context}\n\n"
            "Produce the following sections:\n\n"
            "## PRICING_MODELS\n"
            "For each competitor and the client, describe the pricing model "
            "in use (subscription, per-seat, per-unit, project-based, "
            "value-based, freemium, etc.) and note any hybrid approaches.\n\n"
            "## PRICING_TIERS\n"
            "Create a Markdown table mapping pricing tiers across the "
            "competitive set:\n"
            "- **Columns:** Client and each competitor\n"
            "- **Rows:** Entry-level tier, Mid-tier, Premium/Enterprise tier\n"
            "- **Cell Values:** Price point (or range), what is included, and "
            "any notable limitations\n\n"
            "If competitors serve different segments with separate pricing "
            "structures, include those as additional rows.\n\n"
            "## DISCOUNTING_AND_BUNDLING\n"
            "Summarise known or inferred discounting practices:\n"
            "- Volume discounts\n"
            "- Annual vs. monthly payment incentives\n"
            "- Bundling strategies (products packaged together)\n"
            "- Free-trial or freemium conversion funnels\n"
            "- Promotional or seasonal pricing\n\n"
            "## PRICE_VALUE_POSITIONING\n"
            "Place the client and competitors on a price-value spectrum. "
            "Describe where each player sits:\n"
            "- Budget / economy\n"
            "- Mid-market / value\n"
            "- Premium / luxury\n"
            "Explain whether the client's price point is justified by the "
            "value delivered relative to competitors.\n\n"
            "## PRICING_RISKS\n"
            "Identify pricing-related risks:\n"
            "- Is the client under-pricing relative to value delivered?\n"
            "- Is the client over-pricing relative to feature parity?\n"
            "- Are competitors likely to engage in a price war?\n"
            "- Is there downward price pressure from new entrants or "
            "substitutes?\n\n"
            "## PRICING_OPPORTUNITIES\n"
            "Recommend specific pricing moves:\n"
            "- New tier or packaging opportunities\n"
            "- Price-increase headroom\n"
            "- Value-add bundles that justify higher pricing\n"
            "- Usage-based or outcome-based pricing models to explore\n"
            "- Monetisation of currently free features\n\n"
            "## PRICING_BENCHMARK_SUMMARY\n"
            "A concise paragraph summarising the client's pricing position, "
            "the biggest pricing risk, and the single highest-impact pricing "
            "action to take."
        )
