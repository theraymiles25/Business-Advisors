"""Benchmark Lookup Skill - Prompts for industry benchmarks and performance norms.

Generates targeted prompts for retrieving industry-specific benchmarks
including profit margins, churn rates, conversion rates, pricing norms,
operational metrics, and growth rates.
"""

from __future__ import annotations

from typing import Optional

from models.business_profile import BusinessProfile
from models.financial_profile import FinancialProfile


# ---------------------------------------------------------------------------
# Benchmark categories with metric definitions
# ---------------------------------------------------------------------------

BENCHMARK_CATEGORIES = {
    "financial": {
        "label": "Financial Benchmarks",
        "metrics": [
            "Gross margin percentage",
            "Net profit margin",
            "Operating margin",
            "Revenue per employee",
            "Cost of goods sold as % of revenue",
            "Operating expense ratio",
            "EBITDA margin",
            "Average deal size / contract value",
            "Revenue growth rate (YoY)",
            "Cash conversion cycle",
        ],
    },
    "customer": {
        "label": "Customer Benchmarks",
        "metrics": [
            "Customer acquisition cost (CAC)",
            "Customer lifetime value (LTV)",
            "LTV:CAC ratio",
            "Customer churn rate (monthly and annual)",
            "Customer retention rate",
            "Net Promoter Score (NPS)",
            "Customer satisfaction score (CSAT)",
            "Average revenue per customer (ARPC)",
            "Time to first value",
            "Customer onboarding completion rate",
        ],
    },
    "sales_marketing": {
        "label": "Sales & Marketing Benchmarks",
        "metrics": [
            "Website conversion rate",
            "Lead-to-customer conversion rate",
            "Cost per lead (CPL)",
            "Marketing spend as % of revenue",
            "Sales cycle length",
            "Win rate",
            "Pipeline-to-close ratio",
            "Email open and click-through rates",
            "Social media engagement rate",
            "Content marketing ROI",
        ],
    },
    "operations": {
        "label": "Operational Benchmarks",
        "metrics": [
            "Employee utilization rate",
            "Project delivery on-time rate",
            "Customer support response time",
            "Ticket resolution time",
            "Process error rate",
            "Capacity utilization",
            "Inventory turnover (if applicable)",
            "Order fulfillment time",
            "Quality defect rate",
            "Automation rate",
        ],
    },
    "team": {
        "label": "Team & HR Benchmarks",
        "metrics": [
            "Employee turnover rate",
            "Revenue per employee",
            "Profit per employee",
            "Training hours per employee",
            "Employee satisfaction / engagement score",
            "Time to hire",
            "Cost per hire",
            "Manager-to-employee ratio",
            "Benefits cost as % of payroll",
            "Absenteeism rate",
        ],
    },
    "growth": {
        "label": "Growth Benchmarks",
        "metrics": [
            "Year-over-year revenue growth",
            "Month-over-month revenue growth",
            "Customer growth rate",
            "Market share",
            "Product adoption rate",
            "Expansion revenue (upsell/cross-sell) as % of total",
            "Net revenue retention (NRR)",
            "Gross revenue retention (GRR)",
            "Referral rate",
            "Viral coefficient",
        ],
    },
    "pricing": {
        "label": "Pricing Benchmarks",
        "metrics": [
            "Average price point for comparable offerings",
            "Price-to-value ratio",
            "Discount rate (average discount offered)",
            "Pricing model distribution (hourly, project, subscription, etc.)",
            "Annual price increase rate",
            "Price elasticity indicators",
            "Willingness to pay",
            "Competitor pricing range",
        ],
    },
}


class BenchmarkLookupSkill:
    """Generates prompts for looking up industry-specific benchmark data.

    Provides benchmark categories covering financial, customer, sales,
    operations, team, growth, and pricing metrics. Generates prompts
    tailored to the specific industry and business context.
    """

    # ------------------------------------------------------------------
    # Prompt generation
    # ------------------------------------------------------------------

    def get_prompt(
        self,
        profile: BusinessProfile,
        categories: Optional[list[str]] = None,
        financial_profile: Optional[FinancialProfile] = None,
    ) -> str:
        """Return a prompt for looking up industry benchmarks.

        Args:
            profile: The business profile for context.
            categories: Specific benchmark categories to include.
                If None, all categories are used.
            financial_profile: Optional financial profile for comparison context.

        Returns:
            A structured benchmark lookup prompt.
        """
        context = self.format_context(profile, financial_profile)
        selected = self._select_categories(categories)
        metrics_text = self._format_metrics(selected)

        return (
            "You are a business benchmarking analyst. Look up current industry "
            "benchmark data for the business described below.\n\n"
            f"{context}\n\n"
            "For each metric listed, provide:\n"
            "1. The industry benchmark value (median and top quartile)\n"
            "2. The source or basis for the benchmark\n"
            "3. How the business compares (if current values are provided)\n"
            "4. Whether the business is above, at, or below benchmark\n"
            "5. Specific recommendations if below benchmark\n\n"
            "METRICS TO BENCHMARK:\n\n"
            f"{metrics_text}\n\n"
            "IMPORTANT GUIDELINES:\n"
            "- Use the most recent available data\n"
            "- Specify the benchmark source (e.g., industry report, survey)\n"
            "- Adjust for business size and sub-industry where possible\n"
            "- Note any significant variation by geography or business model\n"
            "- Flag metrics where benchmarks may not be directly comparable\n\n"
            "OUTPUT FORMAT:\n"
            "For each metric:\n"
            "| Metric | Industry Median | Top Quartile | Business Value | Status | Recommendation |\n"
        )

    def format_context(
        self,
        profile: BusinessProfile,
        financial_profile: Optional[FinancialProfile] = None,
    ) -> str:
        """Format business and financial profiles into benchmark context.

        Args:
            profile: The business profile.
            financial_profile: Optional financial profile with current values.

        Returns:
            A formatted context string.
        """
        lines = [
            "BUSINESS FOR BENCHMARKING:",
            f"  Industry: {profile.industry}",
        ]
        if profile.sub_industry:
            lines.append(f"  Sub-Industry: {profile.sub_industry}")
        if profile.business_name:
            lines.append(f"  Business: {profile.business_name}")
        if profile.team_size is not None:
            lines.append(f"  Team Size: {profile.team_size}")
        if profile.years_in_operation is not None:
            lines.append(f"  Years in Operation: {profile.years_in_operation}")
        if profile.location:
            lines.append(f"  Location: {profile.location}")
        if profile.geographic_reach:
            lines.append(f"  Reach: {profile.geographic_reach}")

        if financial_profile:
            lines.append("\nCURRENT FINANCIAL METRICS (compare against benchmarks):")
            if financial_profile.annual_revenue:
                lines.append(
                    f"  Annual Revenue: ${financial_profile.annual_revenue:,.0f}"
                )
            if financial_profile.gross_margin_pct is not None:
                lines.append(
                    f"  Gross Margin: {financial_profile.gross_margin_pct:.1f}%"
                )
            if financial_profile.profit_margin_pct is not None:
                lines.append(
                    f"  Net Margin: {financial_profile.profit_margin_pct:.1f}%"
                )
            if financial_profile.revenue_growth_rate_pct is not None:
                lines.append(
                    f"  Revenue Growth: {financial_profile.revenue_growth_rate_pct:.1f}%"
                )
            if financial_profile.ratios:
                r = financial_profile.ratios
                if r.cac is not None:
                    lines.append(f"  CAC: ${r.cac:,.0f}")
                if r.ltv is not None:
                    lines.append(f"  LTV: ${r.ltv:,.0f}")
                if r.ltv_to_cac_ratio is not None:
                    lines.append(f"  LTV:CAC: {r.ltv_to_cac_ratio:.1f}x")
                if r.revenue_per_employee is not None:
                    lines.append(
                        f"  Revenue/Employee: ${r.revenue_per_employee:,.0f}"
                    )

        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Category access
    # ------------------------------------------------------------------

    def get_categories(self) -> list[str]:
        """Return all available benchmark category keys."""
        return list(BENCHMARK_CATEGORIES.keys())

    def get_category_label(self, category: str) -> str:
        """Return the human-readable label for a category."""
        cat = BENCHMARK_CATEGORIES.get(category)
        if not cat:
            raise ValueError(f"Unknown category: {category}")
        return cat["label"]

    def get_metrics(self, category: str) -> list[str]:
        """Return the list of metrics for a specific category.

        Args:
            category: One of the keys in BENCHMARK_CATEGORIES.

        Returns:
            List of metric description strings.

        Raises:
            ValueError: If the category is not recognized.
        """
        cat = BENCHMARK_CATEGORIES.get(category)
        if not cat:
            raise ValueError(
                f"Unknown category '{category}'. "
                f"Valid categories: {', '.join(BENCHMARK_CATEGORIES.keys())}"
            )
        return cat["metrics"]

    def get_all_metrics_flat(self) -> list[dict[str, str]]:
        """Return every metric with its category as a flat list.

        Returns:
            List of dicts with 'category', 'label', and 'metric' keys.
        """
        result = []
        for key, cat in BENCHMARK_CATEGORIES.items():
            for metric in cat["metrics"]:
                result.append(
                    {"category": key, "label": cat["label"], "metric": metric}
                )
        return result

    # ------------------------------------------------------------------
    # Targeted benchmark prompts
    # ------------------------------------------------------------------

    def get_comparison_prompt(
        self,
        metric_name: str,
        current_value: str,
        industry: str,
        sub_industry: str = "",
    ) -> str:
        """Generate a prompt to compare a single metric against benchmarks.

        Args:
            metric_name: Name of the metric to benchmark.
            current_value: The business's current value for this metric.
            industry: The industry to benchmark against.
            sub_industry: Optional sub-industry for more specific benchmarks.

        Returns:
            A focused comparison prompt.
        """
        industry_str = industry
        if sub_industry:
            industry_str += f" ({sub_industry})"

        return (
            f"What is the industry benchmark for '{metric_name}' in the "
            f"{industry_str} industry?\n\n"
            f"The business's current value is: {current_value}\n\n"
            "Provide:\n"
            "1. Industry median value\n"
            "2. Top quartile (top 25%) value\n"
            "3. Bottom quartile value\n"
            "4. How this business compares\n"
            "5. What specific actions would improve this metric\n"
            "6. Source of benchmark data"
        )

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _select_categories(
        self, categories: Optional[list[str]]
    ) -> dict[str, dict]:
        """Validate and select benchmark categories."""
        if categories is None:
            return BENCHMARK_CATEGORIES
        selected = {}
        for key in categories:
            if key not in BENCHMARK_CATEGORIES:
                raise ValueError(
                    f"Unknown category '{key}'. "
                    f"Valid: {', '.join(BENCHMARK_CATEGORIES.keys())}"
                )
            selected[key] = BENCHMARK_CATEGORIES[key]
        return selected

    def _format_metrics(self, categories: dict[str, dict]) -> str:
        """Format benchmark categories and metrics into numbered blocks."""
        blocks: list[str] = []
        for i, (key, cat) in enumerate(categories.items(), 1):
            header = f"{i}. {cat['label']}"
            metrics = "\n".join(
                f"   - {m}" for m in cat["metrics"]
            )
            blocks.append(f"{header}\n{metrics}")
        return "\n\n".join(blocks)
