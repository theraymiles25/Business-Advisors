from __future__ import annotations


class LTVCalculator:
    """Computes and models customer lifetime value (LTV) for each identified
    segment, incorporating revenue, retention, margin, and discount-rate
    assumptions.

    The output directly feeds the Ideal Customer Profiler and informs
    acquisition budget allocation via LTV:CAC analysis.
    """

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for lifetime value analysis.

        Args:
            context: Formatted string containing business profile,
                financial profile, segmentation data, and prior findings.

        Returns:
            A detailed prompt instructing the LLM to produce a per-segment
            LTV analysis.
        """
        return (
            "You are a customer lifetime value modeling expert. Analyze the "
            "business context below and compute LTV estimates for each "
            "customer segment.\n\n"
            f"{context}\n\n"
            "---\n\n"
            "## LIFETIME_VALUE_ANALYSIS\n\n"
            "Produce a comprehensive lifetime value analysis using the "
            "following framework. State all assumptions explicitly and "
            "provide sensitivity ranges where data is limited.\n\n"
            "FOR EACH CUSTOMER SEGMENT:\n\n"
            "1. **Average Revenue per Customer (ARPC)** -- Estimate the "
            "annualized revenue generated per customer in this segment, "
            "including recurring revenue, one-time purchases, upsells, "
            "and cross-sells.\n\n"
            "2. **Gross Margin per Customer** -- Apply segment-specific "
            "margin assumptions (cost to serve, delivery costs, support "
            "burden) to derive the gross profit contribution per customer.\n\n"
            "3. **Retention Rate** -- Estimate the annual retention rate "
            "for the segment. Differentiate between voluntary and "
            "involuntary churn. Identify any trends in retention over "
            "the customer lifecycle.\n\n"
            "4. **Average Customer Lifespan** -- Calculate the expected "
            "lifespan in years using the formula: 1 / (1 - retention_rate). "
            "Cross-validate with any available tenure data.\n\n"
            "5. **LTV Calculation** -- Compute LTV using:\n"
            "   LTV = ARPC x Gross Margin % x Average Lifespan\n"
            "   Provide a range (conservative, base, optimistic) for each "
            "segment.\n\n"
            "6. **LTV:CAC Ratio** -- Where acquisition cost data is "
            "available, compute the ratio. Flag segments where the ratio "
            "is below 3:1 as needing attention.\n\n"
            "7. **Revenue at Risk** -- For each segment, estimate the "
            "annual revenue at risk from churn and the cumulative LTV "
            "impact of improving retention by 5 and 10 percentage points.\n\n"
            "SUMMARY TABLE:\n"
            "Present a comparison table ranking segments by LTV, including "
            "columns for ARPC, margin, retention rate, lifespan, LTV "
            "(base case), and LTV:CAC ratio.\n\n"
            "Conclude with strategic recommendations on which segments "
            "warrant increased investment in retention and which offer "
            "the best return on acquisition spend."
        )
