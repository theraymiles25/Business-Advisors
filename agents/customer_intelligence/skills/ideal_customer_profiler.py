from __future__ import annotations


class IdealCustomerProfiler:
    """Builds an Ideal Customer Profile (ICP) by synthesizing high-LTV,
    low-churn segment characteristics with qualitative business context.

    The ICP informs go-to-market targeting, product roadmap priorities,
    and sales qualification criteria.
    """

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for ideal customer profile development.

        Args:
            context: Formatted string containing business profile,
                financial profile, segmentation, LTV, churn data, and
                prior findings.

        Returns:
            A detailed prompt instructing the LLM to produce a
            comprehensive Ideal Customer Profile.
        """
        return (
            "You are a strategic customer profiling expert. Analyze the "
            "business context below and build a detailed Ideal Customer "
            "Profile (ICP).\n\n"
            f"{context}\n\n"
            "---\n\n"
            "## IDEAL_CUSTOMER_PROFILE\n\n"
            "Synthesize the segmentation, lifetime value, and churn data "
            "to construct a multi-dimensional ICP. The profile must be "
            "specific enough for sales teams to qualify leads and for "
            "marketing teams to build targeted campaigns.\n\n"
            "PROFILE DIMENSIONS:\n\n"
            "1. **Firmographic Criteria** (B2B) or **Demographic Criteria** "
            "(B2C) -- Industry, company size (revenue, employees), "
            "geography, growth stage, technology stack, organizational "
            "structure. For B2C: age range, income bracket, location, "
            "education, profession.\n\n"
            "2. **Behavioral Criteria** -- Purchasing patterns, engagement "
            "depth, decision-making speed, expansion behavior, advocacy "
            "and referral propensity, willingness to provide feedback.\n\n"
            "3. **Needs-Based Criteria** -- Core problems the ideal "
            "customer is trying to solve, urgency of those problems, "
            "budget authority, prior solutions attempted, pain-point "
            "alignment with the business's value proposition.\n\n"
            "4. **Value Alignment** -- Cultural fit, strategic alignment, "
            "shared values, willingness to collaborate, long-term "
            "partnership orientation versus transactional mindset.\n\n"
            "5. **Economic Criteria** -- Expected LTV range, acceptable "
            "CAC range, margin contribution, payment reliability, "
            "expansion revenue potential.\n\n"
            "6. **Negative Indicators (Anti-ICP)** -- Characteristics "
            "that signal a poor fit: high cost to serve relative to "
            "revenue, misaligned expectations, chronic support burden, "
            "high churn probability.\n\n"
            "APPLICATIONS:\n"
            "- Provide a lead scoring rubric with weighted criteria that "
            "sales teams can apply during qualification.\n"
            "- Recommend targeting criteria for marketing campaigns.\n"
            "- Identify product or service gaps that prevent the business "
            "from fully serving its ICP.\n"
            "- Suggest partnership or channel strategies to reach more "
            "ICP-aligned prospects.\n\n"
            "Conclude with a one-paragraph executive description of the "
            "ideal customer that could be used as a company-wide reference."
        )
