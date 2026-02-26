from __future__ import annotations


class NPSAnalyzer:
    """Provides a Net Promoter Score analysis framework including
    calculation methodology, benchmarking, segment-level breakdowns,
    and actionable follow-up workflows for promoters, passives,
    and detractors.
    """

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for NPS analysis.

        Args:
            context: Formatted string containing business profile,
                financial profile, segmentation, satisfaction data,
                and any existing NPS data from prior findings.

        Returns:
            A detailed prompt instructing the LLM to produce a
            comprehensive NPS analysis framework and action plan.
        """
        return (
            "You are a Net Promoter Score analytics specialist. Analyze "
            "the business context below and produce a comprehensive NPS "
            "analysis framework.\n\n"
            f"{context}\n\n"
            "---\n\n"
            "## NPS_ANALYSIS\n\n"
            "Produce a thorough NPS analysis and action framework. If "
            "existing NPS data is available in the context, analyze it "
            "directly. If not, design the measurement system and provide "
            "industry benchmarks for goal-setting.\n\n"
            "1. **NPS Calculation and Methodology** -- Define the "
            "recommended NPS measurement approach:\n"
            "   - Survey question wording and scale\n"
            "   - Delivery channel (email, in-app, SMS)\n"
            "   - Optimal survey timing (relationship vs. transactional)\n"
            "   - Sample size requirements for statistical significance\n"
            "   - Calculation methodology (% Promoters minus % Detractors)\n\n"
            "2. **Industry Benchmarking** -- Provide relevant NPS "
            "benchmarks for the business's industry and company size. "
            "Identify what constitutes a good, great, and world-class "
            "NPS in this context. Flag if the industry is known for "
            "particularly high or low scores.\n\n"
            "3. **Segment-Level Analysis** -- Break down expected or "
            "actual NPS by:\n"
            "   - Customer segment (high-value vs. standard)\n"
            "   - Tenure cohort (new vs. established)\n"
            "   - Product/service line\n"
            "   - Geographic region (if applicable)\n"
            "   Identify which segments are likely to be promoters and "
            "which are at risk of being detractors.\n\n"
            "4. **Promoter Strategy** -- Design a program to leverage "
            "promoters (score 9-10):\n"
            "   - Referral program structure and incentives\n"
            "   - Case study and testimonial pipeline\n"
            "   - Customer advisory board recruitment\n"
            "   - Social proof amplification\n"
            "   - Co-marketing opportunities\n\n"
            "5. **Passive Conversion** -- Create a plan to convert "
            "passives (score 7-8) into promoters:\n"
            "   - Root cause investigation approach\n"
            "   - Targeted improvement initiatives\n"
            "   - Personalized engagement strategies\n"
            "   - Expected conversion timeline and rate\n\n"
            "6. **Detractor Recovery** -- Build a recovery workflow "
            "for detractors (score 0-6):\n"
            "   - Immediate response protocol (SLA: 24-48 hours)\n"
            "   - Escalation criteria and paths\n"
            "   - Service recovery playbook\n"
            "   - Win-back strategies for churned detractors\n"
            "   - Root cause tracking and systemic fix pipeline\n\n"
            "7. **Trend Analysis and Reporting** -- Define the "
            "reporting framework:\n"
            "   - Tracking cadence (monthly trend, quarterly deep-dive)\n"
            "   - Dashboard metrics (overall NPS, segment NPS, response "
            "rate, follow-up completion rate)\n"
            "   - Statistical significance thresholds for trend alerts\n"
            "   - Executive reporting format\n\n"
            "8. **NPS-to-Revenue Linkage** -- Model the economic "
            "impact of NPS improvements:\n"
            "   - Estimated revenue impact per NPS point improvement\n"
            "   - Correlation between NPS and retention rates\n"
            "   - Correlation between NPS and referral revenue\n"
            "   - ROI framework for NPS improvement initiatives\n\n"
            "Conclude with a prioritized action plan: the three highest-"
            "impact initiatives to improve NPS within the next quarter, "
            "with expected point-improvement estimates for each."
        )
