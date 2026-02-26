from __future__ import annotations


class SatisfactionDriverAnalyzer:
    """Identifies the primary factors that drive customer satisfaction,
    loyalty, and referral behavior.

    Distinguishes between hygiene factors (baseline expectations) and
    delight factors (competitive differentiators) to help the business
    prioritize service improvements and innovation investments.
    """

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for satisfaction driver analysis.

        Args:
            context: Formatted string containing business profile,
                financial profile, segmentation, and prior findings.

        Returns:
            A detailed prompt instructing the LLM to identify and
            prioritize customer satisfaction drivers.
        """
        return (
            "You are a customer experience and satisfaction analytics "
            "expert. Analyze the business context below and identify the "
            "key drivers of customer satisfaction and referral behavior.\n\n"
            f"{context}\n\n"
            "---\n\n"
            "## SATISFACTION_DRIVERS\n\n"
            "Produce a comprehensive analysis of what drives customer "
            "satisfaction, loyalty, and advocacy for this business. "
            "Structure your analysis as follows:\n\n"
            "1. **Hygiene Factors (Must-Haves)** -- Identify the baseline "
            "expectations that customers assume will be met. Failure to "
            "deliver these causes dissatisfaction, but exceeding them "
            "yields diminishing returns. Examples: on-time delivery, "
            "responsive support, product reliability, billing accuracy.\n\n"
            "2. **Performance Factors (Satisfiers)** -- Identify factors "
            "where increased investment produces proportional increases "
            "in satisfaction. These are competitive battleground areas. "
            "Examples: solution quality, customization, reporting depth, "
            "account management.\n\n"
            "3. **Delight Factors (Differentiators)** -- Identify "
            "unexpected value-adds that generate outsized satisfaction "
            "and word-of-mouth. These are difficult for competitors to "
            "replicate. Examples: proactive insights, community access, "
            "strategic advice, surprise gestures.\n\n"
            "4. **Dissatisfaction Triggers** -- Identify the specific "
            "failure points that most strongly drive negative sentiment "
            "and churn. Rank them by severity and frequency. Map each "
            "trigger to the organizational root cause.\n\n"
            "5. **Referral Drivers** -- Analyze what motivates customers "
            "to actively recommend the business. Differentiate between "
            "organic referral behavior and incentivized referral "
            "programs. Identify the characteristics of top referrers.\n\n"
            "6. **Satisfaction-to-Retention Link** -- Model the "
            "relationship between satisfaction levels and retention "
            "rates. Identify the satisfaction threshold below which "
            "churn accelerates and above which referrals increase.\n\n"
            "7. **Segment-Specific Drivers** -- Where segment data is "
            "available, identify how satisfaction drivers vary across "
            "customer segments. High-value segments may have different "
            "priorities than high-volume segments.\n\n"
            "IMPROVEMENT ROADMAP:\n"
            "Conclude with a prioritized roadmap of satisfaction "
            "improvements. Rank initiatives by expected impact on "
            "retention and referral rates, estimated cost, and "
            "implementation complexity. Identify quick wins (< 30 days) "
            "and strategic investments (3-6 months)."
        )
