from __future__ import annotations


class CustomerSegmenter:
    """Groups customers into actionable segments by revenue contribution,
    purchasing behavior, industry vertical, and engagement level.

    The segmentation framework produces mutually exclusive, collectively
    exhaustive segments that can be used downstream by the LTV calculator,
    churn analyzer, and ideal customer profiler.
    """

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for customer segmentation analysis.

        Args:
            context: Formatted string containing business profile,
                financial profile, and any prior agent findings.

        Returns:
            A detailed prompt instructing the LLM to produce a customer
            segmentation analysis.
        """
        return (
            "You are a customer segmentation specialist. Analyze the business "
            "context below and produce a comprehensive customer segmentation.\n\n"
            f"{context}\n\n"
            "---\n\n"
            "## CUSTOMER_SEGMENTATION\n\n"
            "Produce a detailed customer segmentation using the following "
            "dimensions. For each segment, provide all available data points "
            "and flag any assumptions.\n\n"
            "DIMENSIONS TO EVALUATE:\n"
            "1. **Revenue Contribution** -- Rank segments by annual revenue "
            "contribution (absolute dollars and percentage of total). Identify "
            "the Pareto distribution: which segments constitute the top 20% of "
            "revenue? Which are in the long tail?\n\n"
            "2. **Purchasing Behavior** -- Characterize each segment by "
            "purchase frequency, average order/contract value, buying cycle "
            "length, upsell/cross-sell receptiveness, and payment reliability.\n\n"
            "3. **Industry Vertical** -- If B2B, segment by client industry. "
            "Identify verticals with the strongest product-market fit, highest "
            "willingness to pay, and lowest cost to serve. If B2C, segment by "
            "demographic or psychographic clusters.\n\n"
            "4. **Engagement Level** -- Classify segments on a spectrum from "
            "highly engaged (power users, advocates, high NPS) to disengaged "
            "(dormant, low usage, at-risk). Map engagement signals to "
            "observable behaviors.\n\n"
            "5. **Lifecycle Stage** -- Segment by customer maturity: new "
            "customers (0-3 months), developing (3-12 months), established "
            "(1-3 years), and long-tenure (3+ years). Identify migration "
            "patterns between stages.\n\n"
            "OUTPUT FORMAT:\n"
            "For each segment provide:\n"
            "- Segment name and concise description\n"
            "- Estimated size (count or percentage of customer base)\n"
            "- Revenue contribution (absolute and percentage)\n"
            "- Key behavioral characteristics\n"
            "- Growth trajectory (growing, stable, or declining)\n"
            "- Strategic priority (invest, maintain, monitor, or divest)\n\n"
            "Conclude with a segmentation matrix summarizing the actionable "
            "insights and recommended next steps for each segment."
        )
