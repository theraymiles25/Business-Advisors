from __future__ import annotations


class ChurnAnalyzer:
    """Identifies churn patterns, at-risk behavioral indicators, and
    revenue impact of customer attrition across segments.

    Produces early-warning triggers and retention intervention
    recommendations calibrated to the business's operational capacity.
    """

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for churn analysis.

        Args:
            context: Formatted string containing business profile,
                financial profile, segmentation and LTV data, and
                prior findings.

        Returns:
            A detailed prompt instructing the LLM to produce a churn
            analysis with early-warning indicators and interventions.
        """
        return (
            "You are a customer retention and churn analytics specialist. "
            "Analyze the business context below and produce a comprehensive "
            "churn analysis.\n\n"
            f"{context}\n\n"
            "---\n\n"
            "## CHURN_ANALYSIS\n\n"
            "Produce a thorough churn analysis covering the following areas. "
            "Ground every assertion in the provided data; where data is "
            "insufficient, state assumptions and flag the gap.\n\n"
            "1. **Churn Rate Estimation** -- Estimate the overall annual "
            "customer churn rate and, where possible, the revenue churn "
            "rate (gross and net). Break down churn rates by customer "
            "segment, tenure cohort, and contract type.\n\n"
            "2. **Churn Patterns** -- Identify temporal patterns in churn "
            "(seasonal peaks, post-onboarding drop-off, contract renewal "
            "cliff). Map the customer journey to pinpoint the stages with "
            "the highest attrition risk.\n\n"
            "3. **At-Risk Indicators** -- Define a set of observable "
            "leading indicators that predict churn 30-90 days before it "
            "occurs. Examples include declining engagement, support ticket "
            "spikes, payment delays, reduced usage, and lack of expansion. "
            "Rank indicators by predictive strength.\n\n"
            "4. **Root Cause Analysis** -- Identify the primary drivers of "
            "churn. Distinguish between controllable factors (service "
            "quality, pricing, onboarding gaps) and uncontrollable factors "
            "(market shifts, M&A, budget cuts). For each driver, estimate "
            "its contribution to total churn.\n\n"
            "5. **Revenue Impact** -- Quantify the annualized revenue loss "
            "from churn. Model the impact under current trajectory versus "
            "improved retention scenarios (reduce churn by 10%, 25%, 50%). "
            "Express the dollar value of each percentage-point improvement.\n\n"
            "6. **Early-Warning System Design** -- Propose a practical "
            "early-warning framework that the business can implement with "
            "its current tools. Define trigger thresholds, alert ownership, "
            "and escalation paths.\n\n"
            "7. **Retention Interventions** -- Recommend specific "
            "interventions for each at-risk segment, including proactive "
            "outreach playbooks, re-engagement campaigns, loyalty "
            "incentives, and service recovery protocols. Prioritize by "
            "expected ROI.\n\n"
            "Conclude with a churn risk scorecard that ranks segments from "
            "highest to lowest risk, paired with the single most impactful "
            "retention lever for each."
        )
