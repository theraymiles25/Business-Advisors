from __future__ import annotations


class FeedbackLoopBuilder:
    """Designs systems for ongoing customer feedback collection, analysis,
    and action -- including surveys, NPS programs, review management,
    and closed-loop follow-up processes.

    The goal is a sustainable feedback engine that continuously informs
    product, service, and experience improvements.
    """

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for feedback loop system design.

        Args:
            context: Formatted string containing business profile,
                financial profile, segmentation, satisfaction data,
                and prior findings.

        Returns:
            A detailed prompt instructing the LLM to design a
            comprehensive customer feedback system.
        """
        return (
            "You are a voice-of-customer program architect. Analyze the "
            "business context below and design a complete customer "
            "feedback loop system.\n\n"
            f"{context}\n\n"
            "---\n\n"
            "## FEEDBACK_LOOP_DESIGN\n\n"
            "Design a practical, sustainable customer feedback system "
            "appropriate for this business's size, industry, and "
            "operational maturity. Cover the following components:\n\n"
            "1. **Feedback Collection Channels** -- Recommend the optimal "
            "mix of feedback channels for this business. Consider:\n"
            "   - Transactional surveys (post-purchase, post-support)\n"
            "   - Relationship surveys (quarterly/annual NPS or CSAT)\n"
            "   - In-app or on-site feedback widgets\n"
            "   - Customer advisory boards or focus groups\n"
            "   - Social media and online review monitoring\n"
            "   - Sales and support team feedback logs\n"
            "   - Exit interviews for churned customers\n"
            "   For each channel, specify timing, frequency, target "
            "audience, and expected response rates.\n\n"
            "2. **Survey Design** -- Provide guidance on survey structure:\n"
            "   - Maximum question count per survey type\n"
            "   - Mix of quantitative (rating scales) and qualitative "
            "(open-ended) questions\n"
            "   - Key questions to include for each survey type\n"
            "   - Branching logic recommendations\n"
            "   - Incentive strategies to improve response rates\n\n"
            "3. **NPS Program** -- Design a Net Promoter Score program:\n"
            "   - Survey cadence and delivery method\n"
            "   - Segmentation of promoters, passives, and detractors\n"
            "   - Follow-up workflows for each category\n"
            "   - NPS trend tracking and benchmarking\n\n"
            "4. **Review Management** -- Create a system for managing "
            "online reviews and testimonials:\n"
            "   - Platforms to monitor\n"
            "   - Response protocols and SLAs\n"
            "   - Review solicitation strategy\n"
            "   - Negative review escalation process\n\n"
            "5. **Closed-Loop Process** -- Define the end-to-end process "
            "for turning feedback into action:\n"
            "   - Feedback aggregation and categorization\n"
            "   - Triage and prioritization criteria\n"
            "   - Assignment and accountability structure\n"
            "   - Customer communication after action is taken\n"
            "   - Measurement of impact from changes made\n\n"
            "6. **Tools and Automation** -- Recommend specific tool "
            "categories (or named tools where appropriate) for:\n"
            "   - Survey distribution and analysis\n"
            "   - Sentiment analysis and text mining\n"
            "   - Review monitoring and response\n"
            "   - Feedback dashboarding and reporting\n\n"
            "7. **Governance and Cadence** -- Define:\n"
            "   - Who owns the feedback program\n"
            "   - Reporting cadence (weekly, monthly, quarterly)\n"
            "   - Executive review schedule\n"
            "   - Annual program review and iteration cycle\n\n"
            "Conclude with a 90-day implementation plan that sequences "
            "the launch of each component, starting with the highest-impact, "
            "lowest-effort channel."
        )
