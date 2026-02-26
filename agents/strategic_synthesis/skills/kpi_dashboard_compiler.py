"""KPI Dashboard Compiler Skill.

Aggregates KPIs from all 12 upstream agents into a single master dashboard
organized by business domain, with current values, targets, measurement
frequency, and health indicators.
"""

from __future__ import annotations


class KPIDashboardCompiler:
    """Compiles a master KPI dashboard from all agent reports.

    Each upstream agent proposes KPIs relevant to its domain. This skill
    collects them all, deduplicates overlapping metrics, organizes them
    into a coherent dashboard structure, and ensures every KPI has a
    current value, a target, and a measurement cadence.
    """

    def get_prompt(self, context: str) -> str:
        """Build a KPI dashboard compilation prompt.

        Args:
            context: Pre-formatted string containing all agent reports
                (specifically their KPI sections), the business profile,
                and the financial profile.

        Returns:
            A prompt string ready to be sent to the LLM via
            ``BaseAgent.call_skill()``.
        """
        return (
            "You are a business intelligence specialist compiling a master "
            "KPI dashboard. Your task is to aggregate the KPIs proposed by "
            "all 12 upstream agents into a single, coherent dashboard that "
            "a business owner can review weekly.\n\n"
            "## COMPILATION INSTRUCTIONS\n\n"
            "### 1. KPI Collection\n"
            "Extract every KPI mentioned in any agent report. Record:\n"
            "- KPI name\n"
            "- Source agent\n"
            "- Current value (if provided)\n"
            "- Target value (if provided)\n"
            "- Measurement method\n"
            "- Recommended frequency\n\n"
            "### 2. Deduplication\n"
            "Multiple agents may propose the same or overlapping KPIs. "
            "Merge duplicates, keeping the most specific definition and "
            "the most ambitious (but realistic) target. Note which agents "
            "contributed to the merged KPI.\n\n"
            "### 3. Gap Filling\n"
            "For any KPI missing a current value, estimate it from the "
            "financial profile or business profile data. Mark estimates "
            "clearly.\n"
            "For any KPI missing a target, propose a reasonable target "
            "based on industry benchmarks for a business of this size "
            "and stage. Mark as recommended target.\n\n"
            "### 4. Dashboard Organization\n"
            "Group KPIs into these five domains:\n\n"
            "**Financial Health KPIs:**\n"
            "Revenue, margins, cash flow, runway, profitability metrics.\n\n"
            "**Customer KPIs:**\n"
            "Retention, churn, LTV, CAC, NPS, satisfaction scores.\n\n"
            "**Operations KPIs:**\n"
            "Efficiency ratios, process cycle times, SOP compliance, "
            "quality metrics.\n\n"
            "**Growth KPIs:**\n"
            "New customer acquisition, revenue growth rate, market share, "
            "pipeline metrics, product development velocity.\n\n"
            "**Risk KPIs:**\n"
            "Compliance scores, revenue concentration, key-person risk, "
            "cash runway, debt-to-equity ratio.\n\n"
            "### 5. Health Indicators\n"
            "For each KPI, assign a health status:\n"
            "- GREEN: On track or exceeding target\n"
            "- YELLOW: Within 10-20% of target, needs monitoring\n"
            "- RED: Below target by >20%, requires immediate attention\n"
            "- GRAY: No data available, measurement not yet established\n\n"
            "### 6. Priority KPIs\n"
            "Select the top 10-15 KPIs that the business owner should "
            "review WEEKLY. These are the vital signs of the business.\n\n"
            "## OUTPUT FORMAT\n\n"
            "## MASTER_KPI_DASHBOARD\n"
            "Present the full dashboard as a table:\n"
            "| Domain | KPI Name | Source Agent(s) | Current Value | "
            "Target Value | Health | Frequency | Measurement Method |\n\n"
            "## PRIORITY_KPIS\n"
            "List the top 10-15 weekly-review KPIs with brief rationale "
            "for why each was selected.\n\n"
            "## KPI_GAPS\n"
            "List any business-critical metrics that NO agent proposed. "
            "Recommend adding them with definitions and targets.\n\n"
            "## MEASUREMENT_SETUP\n"
            "For each KPI currently showing GRAY status, recommend the "
            "tool, process, or data source needed to begin tracking it.\n\n"
            "---\n\n"
            f"{context}"
        )
