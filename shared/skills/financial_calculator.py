"""Financial Calculator Skill - Performs financial computations for business analysis.

Provides actual calculation methods for margins, ratios, break-even analysis,
LTV, CAC, projections, unit economics, and more. Also generates prompts for
the LLM to interpret results and provide financial commentary.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Optional

from models.business_profile import BusinessProfile
from models.financial_profile import FinancialProfile


@dataclass
class CalculationResult:
    """Container for a single financial calculation result."""

    metric: str
    value: float
    formatted: str
    interpretation: str = ""
    benchmark_note: str = ""


@dataclass
class ProjectionRow:
    """A single row in a financial projection."""

    period: int
    label: str
    revenue: float
    expenses: float
    profit: float
    cumulative_profit: float
    margin_pct: float


@dataclass
class UnitEconomics:
    """Unit economics breakdown for a product or service."""

    offering_name: str
    price_per_unit: float
    variable_cost_per_unit: float
    contribution_margin: float
    contribution_margin_pct: float
    break_even_units: int
    monthly_fixed_costs: float


class FinancialCalculatorSkill:
    """Performs real financial calculations and generates interpretive prompts.

    Unlike prompt-only skills, this skill contains actual computation logic
    for margins, ratios, break-even analysis, LTV/CAC, projections, and
    unit economics. It also provides prompt generation for LLM-based
    interpretation of the calculated results.
    """

    # ------------------------------------------------------------------
    # Prompt generation
    # ------------------------------------------------------------------

    def get_prompt(self, profile: FinancialProfile) -> str:
        """Return a prompt for the LLM to provide comprehensive financial analysis.

        Computes all available metrics and asks the LLM to interpret them.

        Args:
            profile: The financial profile to analyze.

        Returns:
            A prompt string including computed metrics and analysis instructions.
        """
        results = self.compute_all_metrics(profile)
        metrics_text = self._format_results(results)

        return (
            "You are a senior financial analyst. Review the following computed "
            "financial metrics and provide expert interpretation.\n\n"
            f"COMPUTED FINANCIAL METRICS:\n{metrics_text}\n\n"
            "For each metric, provide:\n"
            "1. What this number means for the business health\n"
            "2. Whether it falls within healthy ranges for the industry\n"
            "3. Red flags or positive signals\n"
            "4. Specific actions to improve the metric if needed\n\n"
            "Then provide an overall financial health assessment:\n"
            "- Financial health score (1-10)\n"
            "- Top 3 financial strengths\n"
            "- Top 3 financial risks\n"
            "- Recommended financial priorities"
        )

    def format_context(
        self, profile: FinancialProfile, profile_biz: Optional[BusinessProfile] = None
    ) -> str:
        """Format financial metrics into a context block for other skills/agents.

        Args:
            profile: The financial profile.
            profile_biz: Optional business profile for additional context.

        Returns:
            A formatted context string.
        """
        results = self.compute_all_metrics(profile)
        lines = ["FINANCIAL METRICS:"]
        for r in results:
            lines.append(f"  {r.metric}: {r.formatted}")
            if r.interpretation:
                lines.append(f"    -> {r.interpretation}")
        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Core calculation methods
    # ------------------------------------------------------------------

    def compute_all_metrics(self, profile: FinancialProfile) -> list[CalculationResult]:
        """Compute all available financial metrics from the profile.

        Args:
            profile: The financial profile with raw financial data.

        Returns:
            List of CalculationResult objects.
        """
        results: list[CalculationResult] = []

        # Margins
        if profile.annual_revenue and profile.annual_revenue > 0:
            if profile.gross_margin_pct is not None:
                results.append(
                    CalculationResult(
                        metric="Gross Margin",
                        value=profile.gross_margin_pct,
                        formatted=f"{profile.gross_margin_pct:.1f}%",
                        interpretation=self._interpret_gross_margin(profile.gross_margin_pct),
                    )
                )
            if profile.annual_profit is not None:
                net_margin = (profile.annual_profit / profile.annual_revenue) * 100
                results.append(
                    CalculationResult(
                        metric="Net Profit Margin",
                        value=net_margin,
                        formatted=f"{net_margin:.1f}%",
                        interpretation=self._interpret_net_margin(net_margin),
                    )
                )
            if profile.annual_expenses is not None:
                operating_margin = (
                    (profile.annual_revenue - profile.annual_expenses) / profile.annual_revenue
                ) * 100
                results.append(
                    CalculationResult(
                        metric="Operating Margin",
                        value=operating_margin,
                        formatted=f"{operating_margin:.1f}%",
                    )
                )

        # Revenue per employee
        rpe = self.calculate_revenue_per_employee(profile)
        if rpe is not None:
            results.append(rpe)

        # LTV / CAC
        ltv_result = self.calculate_ltv(profile)
        if ltv_result is not None:
            results.append(ltv_result)

        cac_result = self.calculate_cac(profile)
        if cac_result is not None:
            results.append(cac_result)

        ltv_cac = self.calculate_ltv_to_cac(profile)
        if ltv_cac is not None:
            results.append(ltv_cac)

        # Break-even
        be = self.calculate_break_even(profile)
        if be is not None:
            results.append(be)

        # Cash metrics
        if profile.cash_reserves is not None and profile.monthly_burn_rate:
            runway = profile.cash_reserves / profile.monthly_burn_rate
            results.append(
                CalculationResult(
                    metric="Cash Runway",
                    value=runway,
                    formatted=f"{runway:.1f} months",
                    interpretation=self._interpret_runway(runway),
                )
            )

        # Current ratio approximation
        cr = self.calculate_current_ratio(profile)
        if cr is not None:
            results.append(cr)

        # Revenue concentration risk
        if profile.pct_revenue_from_top_client is not None:
            results.append(
                CalculationResult(
                    metric="Revenue Concentration (Top Client)",
                    value=profile.pct_revenue_from_top_client,
                    formatted=f"{profile.pct_revenue_from_top_client:.1f}%",
                    interpretation=self._interpret_concentration(
                        profile.pct_revenue_from_top_client
                    ),
                )
            )

        # Revenue growth
        if profile.revenue_growth_rate_pct is not None:
            results.append(
                CalculationResult(
                    metric="Revenue Growth Rate",
                    value=profile.revenue_growth_rate_pct,
                    formatted=f"{profile.revenue_growth_rate_pct:.1f}%",
                    interpretation=self._interpret_growth(profile.revenue_growth_rate_pct),
                )
            )

        # Debt-to-revenue ratio
        if profile.total_debt and profile.annual_revenue and profile.annual_revenue > 0:
            dtr = (profile.total_debt / profile.annual_revenue) * 100
            results.append(
                CalculationResult(
                    metric="Debt-to-Revenue Ratio",
                    value=dtr,
                    formatted=f"{dtr:.1f}%",
                    interpretation=(
                        "Healthy" if dtr < 50 else "Moderate" if dtr < 100 else "High leverage"
                    ),
                )
            )

        return results

    def calculate_gross_margin(
        self, revenue: float, cogs: float
    ) -> CalculationResult:
        """Calculate gross margin percentage.

        Args:
            revenue: Total revenue.
            cogs: Cost of goods sold.

        Returns:
            CalculationResult with gross margin.
        """
        if revenue <= 0:
            return CalculationResult(
                metric="Gross Margin",
                value=0.0,
                formatted="N/A (no revenue)",
                interpretation="Cannot calculate without positive revenue.",
            )
        margin = ((revenue - cogs) / revenue) * 100
        return CalculationResult(
            metric="Gross Margin",
            value=margin,
            formatted=f"{margin:.1f}%",
            interpretation=self._interpret_gross_margin(margin),
        )

    def calculate_net_margin(
        self, revenue: float, total_expenses: float
    ) -> CalculationResult:
        """Calculate net profit margin percentage.

        Args:
            revenue: Total revenue.
            total_expenses: Total expenses including COGS.

        Returns:
            CalculationResult with net margin.
        """
        if revenue <= 0:
            return CalculationResult(
                metric="Net Profit Margin",
                value=0.0,
                formatted="N/A (no revenue)",
                interpretation="Cannot calculate without positive revenue.",
            )
        profit = revenue - total_expenses
        margin = (profit / revenue) * 100
        return CalculationResult(
            metric="Net Profit Margin",
            value=margin,
            formatted=f"{margin:.1f}%",
            interpretation=self._interpret_net_margin(margin),
        )

    def calculate_break_even(
        self,
        profile: Optional[FinancialProfile] = None,
        *,
        fixed_costs: Optional[float] = None,
        price_per_unit: Optional[float] = None,
        variable_cost_per_unit: Optional[float] = None,
    ) -> Optional[CalculationResult]:
        """Calculate break-even point in monthly revenue or units.

        Can use either a FinancialProfile or explicit parameters.

        Args:
            profile: Financial profile (uses fixed expenses and revenue data).
            fixed_costs: Monthly fixed costs (used if profile not provided).
            price_per_unit: Price per unit (for unit-based break-even).
            variable_cost_per_unit: Variable cost per unit.

        Returns:
            CalculationResult or None if insufficient data.
        """
        if profile is not None:
            monthly_fixed = profile.get_total_monthly_fixed()
            if monthly_fixed <= 0 and profile.monthly_expenses:
                monthly_fixed = profile.monthly_expenses * 0.6  # estimate 60% fixed
            if monthly_fixed <= 0:
                return None

            if profile.gross_margin_pct and profile.gross_margin_pct > 0:
                be_revenue = monthly_fixed / (profile.gross_margin_pct / 100)
                return CalculationResult(
                    metric="Break-Even Monthly Revenue",
                    value=be_revenue,
                    formatted=f"${be_revenue:,.0f}/month",
                    interpretation=(
                        f"Must generate ${be_revenue:,.0f}/month to cover fixed costs"
                    ),
                )
            return None

        if fixed_costs and price_per_unit and variable_cost_per_unit is not None:
            contribution = price_per_unit - variable_cost_per_unit
            if contribution <= 0:
                return CalculationResult(
                    metric="Break-Even Units",
                    value=float("inf"),
                    formatted="Never (negative contribution margin)",
                    interpretation="Price does not cover variable costs.",
                )
            units = math.ceil(fixed_costs / contribution)
            return CalculationResult(
                metric="Break-Even Units",
                value=float(units),
                formatted=f"{units:,} units/month",
                interpretation=f"Need to sell {units} units at ${price_per_unit:.2f} each",
            )
        return None

    def calculate_ltv(
        self,
        profile: Optional[FinancialProfile] = None,
        *,
        avg_revenue_per_customer: Optional[float] = None,
        gross_margin_pct: Optional[float] = None,
        avg_lifespan_months: Optional[float] = None,
    ) -> Optional[CalculationResult]:
        """Calculate Customer Lifetime Value (LTV).

        LTV = Average Revenue per Customer per Month * Gross Margin % * Average Lifespan

        Args:
            profile: Financial profile for auto-extraction.
            avg_revenue_per_customer: Monthly revenue per customer.
            gross_margin_pct: Gross margin percentage (0-100).
            avg_lifespan_months: Average customer lifespan in months.

        Returns:
            CalculationResult or None if insufficient data.
        """
        arpc = avg_revenue_per_customer
        gm = gross_margin_pct
        lifespan = avg_lifespan_months

        if profile is not None:
            if profile.ratios and profile.ratios.ltv:
                return CalculationResult(
                    metric="Customer LTV",
                    value=profile.ratios.ltv,
                    formatted=f"${profile.ratios.ltv:,.2f}",
                )
            if arpc is None and profile.average_revenue_per_customer:
                arpc = profile.average_revenue_per_customer / 12  # annualized to monthly
            if gm is None and profile.gross_margin_pct:
                gm = profile.gross_margin_pct

        if arpc is not None and gm is not None and lifespan is not None:
            ltv = arpc * (gm / 100) * lifespan
            return CalculationResult(
                metric="Customer LTV",
                value=ltv,
                formatted=f"${ltv:,.2f}",
                interpretation=f"Each customer is worth ~${ltv:,.0f} over their lifetime",
            )
        return None

    def calculate_cac(
        self,
        profile: Optional[FinancialProfile] = None,
        *,
        marketing_spend: Optional[float] = None,
        new_customers: Optional[int] = None,
    ) -> Optional[CalculationResult]:
        """Calculate Customer Acquisition Cost (CAC).

        CAC = Total Marketing Spend / Number of New Customers Acquired

        Args:
            profile: Financial profile for auto-extraction.
            marketing_spend: Total marketing/sales spend for the period.
            new_customers: Number of new customers acquired in the period.

        Returns:
            CalculationResult or None if insufficient data.
        """
        if profile is not None and profile.ratios and profile.ratios.cac:
            return CalculationResult(
                metric="Customer Acquisition Cost (CAC)",
                value=profile.ratios.cac,
                formatted=f"${profile.ratios.cac:,.2f}",
            )
        if marketing_spend is not None and new_customers and new_customers > 0:
            cac = marketing_spend / new_customers
            return CalculationResult(
                metric="Customer Acquisition Cost (CAC)",
                value=cac,
                formatted=f"${cac:,.2f}",
                interpretation=f"Costs ${cac:,.0f} to acquire each new customer",
            )
        return None

    def calculate_ltv_to_cac(
        self,
        profile: Optional[FinancialProfile] = None,
        *,
        ltv: Optional[float] = None,
        cac: Optional[float] = None,
    ) -> Optional[CalculationResult]:
        """Calculate the LTV:CAC ratio.

        A healthy ratio is typically 3:1 or higher.

        Args:
            profile: Financial profile for auto-extraction.
            ltv: Customer lifetime value.
            cac: Customer acquisition cost.

        Returns:
            CalculationResult or None if insufficient data.
        """
        if profile is not None and profile.ratios:
            if profile.ratios.ltv_to_cac_ratio:
                ratio = profile.ratios.ltv_to_cac_ratio
                return CalculationResult(
                    metric="LTV:CAC Ratio",
                    value=ratio,
                    formatted=f"{ratio:.1f}x",
                    interpretation=self._interpret_ltv_cac(ratio),
                )
            if profile.ratios.ltv and profile.ratios.cac and profile.ratios.cac > 0:
                ratio = profile.ratios.ltv / profile.ratios.cac
                return CalculationResult(
                    metric="LTV:CAC Ratio",
                    value=ratio,
                    formatted=f"{ratio:.1f}x",
                    interpretation=self._interpret_ltv_cac(ratio),
                )

        if ltv is not None and cac is not None and cac > 0:
            ratio = ltv / cac
            return CalculationResult(
                metric="LTV:CAC Ratio",
                value=ratio,
                formatted=f"{ratio:.1f}x",
                interpretation=self._interpret_ltv_cac(ratio),
            )
        return None

    def calculate_revenue_per_employee(
        self,
        profile: Optional[FinancialProfile] = None,
        *,
        annual_revenue: Optional[float] = None,
        employee_count: Optional[int] = None,
    ) -> Optional[CalculationResult]:
        """Calculate revenue per employee.

        Args:
            profile: Financial profile for auto-extraction.
            annual_revenue: Total annual revenue.
            employee_count: Total number of employees.

        Returns:
            CalculationResult or None if insufficient data.
        """
        if profile is not None and profile.ratios and profile.ratios.revenue_per_employee:
            rpe = profile.ratios.revenue_per_employee
            return CalculationResult(
                metric="Revenue per Employee",
                value=rpe,
                formatted=f"${rpe:,.0f}",
            )
        if annual_revenue is not None and employee_count and employee_count > 0:
            rpe = annual_revenue / employee_count
            return CalculationResult(
                metric="Revenue per Employee",
                value=rpe,
                formatted=f"${rpe:,.0f}",
                interpretation=f"Each employee generates ~${rpe:,.0f} in annual revenue",
            )
        return None

    def calculate_current_ratio(
        self, profile: FinancialProfile
    ) -> Optional[CalculationResult]:
        """Approximate the current ratio from available data.

        Uses cash + accounts receivable as current assets and
        accounts payable + short-term debt service as current liabilities.

        Args:
            profile: The financial profile.

        Returns:
            CalculationResult or None if insufficient data.
        """
        if profile.ratios and profile.ratios.current_ratio:
            cr = profile.ratios.current_ratio
            return CalculationResult(
                metric="Current Ratio",
                value=cr,
                formatted=f"{cr:.2f}",
                interpretation=self._interpret_current_ratio(cr),
            )
        current_assets = (profile.cash_reserves or 0) + (profile.accounts_receivable or 0)
        current_liabilities = (profile.accounts_payable or 0) + (
            (profile.monthly_debt_service or 0) * 12
        )
        if current_assets > 0 and current_liabilities > 0:
            cr = current_assets / current_liabilities
            return CalculationResult(
                metric="Current Ratio (Estimated)",
                value=cr,
                formatted=f"{cr:.2f}",
                interpretation=self._interpret_current_ratio(cr),
            )
        return None

    def calculate_unit_economics(
        self,
        offering_name: str,
        price_per_unit: float,
        variable_cost_per_unit: float,
        monthly_fixed_costs: float,
    ) -> UnitEconomics:
        """Calculate complete unit economics for a product or service.

        Args:
            offering_name: Name of the product/service.
            price_per_unit: Revenue per unit sold.
            variable_cost_per_unit: Variable cost to produce/deliver one unit.
            monthly_fixed_costs: Total monthly fixed costs to allocate.

        Returns:
            UnitEconomics dataclass with all computed values.
        """
        contribution_margin = price_per_unit - variable_cost_per_unit
        contribution_margin_pct = (
            (contribution_margin / price_per_unit * 100) if price_per_unit > 0 else 0.0
        )
        if contribution_margin > 0:
            break_even_units = math.ceil(monthly_fixed_costs / contribution_margin)
        else:
            break_even_units = -1  # indicates impossible

        return UnitEconomics(
            offering_name=offering_name,
            price_per_unit=price_per_unit,
            variable_cost_per_unit=variable_cost_per_unit,
            contribution_margin=contribution_margin,
            contribution_margin_pct=contribution_margin_pct,
            break_even_units=break_even_units,
            monthly_fixed_costs=monthly_fixed_costs,
        )

    def generate_projection(
        self,
        starting_monthly_revenue: float,
        starting_monthly_expenses: float,
        revenue_growth_rate_monthly: float,
        expense_growth_rate_monthly: float,
        periods: int = 12,
        period_label: str = "Month",
    ) -> list[ProjectionRow]:
        """Generate a financial projection over multiple periods.

        Args:
            starting_monthly_revenue: Revenue in period 1.
            starting_monthly_expenses: Expenses in period 1.
            revenue_growth_rate_monthly: Monthly revenue growth rate (e.g., 0.05 for 5%).
            expense_growth_rate_monthly: Monthly expense growth rate (e.g., 0.02 for 2%).
            periods: Number of periods to project.
            period_label: Label for each period (e.g., "Month", "Quarter").

        Returns:
            List of ProjectionRow objects.
        """
        rows: list[ProjectionRow] = []
        cumulative = 0.0
        revenue = starting_monthly_revenue
        expenses = starting_monthly_expenses

        for i in range(1, periods + 1):
            profit = revenue - expenses
            cumulative += profit
            margin = (profit / revenue * 100) if revenue > 0 else 0.0
            rows.append(
                ProjectionRow(
                    period=i,
                    label=f"{period_label} {i}",
                    revenue=round(revenue, 2),
                    expenses=round(expenses, 2),
                    profit=round(profit, 2),
                    cumulative_profit=round(cumulative, 2),
                    margin_pct=round(margin, 1),
                )
            )
            revenue *= 1 + revenue_growth_rate_monthly
            expenses *= 1 + expense_growth_rate_monthly

        return rows

    def format_projection_table(self, rows: list[ProjectionRow]) -> str:
        """Format projection rows as a Markdown table.

        Args:
            rows: List of ProjectionRow objects.

        Returns:
            A Markdown-formatted table string.
        """
        lines = [
            "| Period | Revenue | Expenses | Profit | Cumulative | Margin |",
            "|--------|---------|----------|--------|------------|--------|",
        ]
        for r in rows:
            lines.append(
                f"| {r.label} | ${r.revenue:,.0f} | ${r.expenses:,.0f} | "
                f"${r.profit:,.0f} | ${r.cumulative_profit:,.0f} | {r.margin_pct:.1f}% |"
            )
        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Interpretation helpers
    # ------------------------------------------------------------------

    def _interpret_gross_margin(self, margin: float) -> str:
        if margin >= 70:
            return "Excellent gross margin - strong pricing power and cost efficiency"
        if margin >= 50:
            return "Good gross margin - healthy cost structure"
        if margin >= 30:
            return "Moderate gross margin - review COGS for optimization opportunities"
        if margin >= 0:
            return "Low gross margin - significant cost optimization needed"
        return "Negative gross margin - costs exceed revenue, urgent action required"

    def _interpret_net_margin(self, margin: float) -> str:
        if margin >= 20:
            return "Strong net profitability"
        if margin >= 10:
            return "Healthy net margin for most industries"
        if margin >= 5:
            return "Thin margin - limited room for error"
        if margin >= 0:
            return "Very thin margin - review expense structure"
        return "Negative margin - business is losing money"

    def _interpret_runway(self, months: float) -> str:
        if months >= 18:
            return "Strong cash position - well-funded"
        if months >= 12:
            return "Comfortable runway for planning"
        if months >= 6:
            return "Adequate but should plan for fundraising or profitability"
        if months >= 3:
            return "Short runway - urgent need for revenue growth or funding"
        return "Critical - less than 3 months of cash remaining"

    def _interpret_ltv_cac(self, ratio: float) -> str:
        if ratio >= 5:
            return "Excellent - may be underinvesting in growth"
        if ratio >= 3:
            return "Healthy LTV:CAC ratio (3x+ is the benchmark)"
        if ratio >= 1:
            return "Below benchmark - acquisition costs too high or retention too low"
        return "Unsustainable - losing money on each customer acquired"

    def _interpret_concentration(self, pct: float) -> str:
        if pct >= 50:
            return "Critical risk - losing this client would be catastrophic"
        if pct >= 30:
            return "High concentration risk - diversification needed urgently"
        if pct >= 20:
            return "Moderate concentration - work on diversifying revenue"
        return "Healthy diversification"

    def _interpret_growth(self, rate: float) -> str:
        if rate >= 50:
            return "Hypergrowth - ensure operations can scale"
        if rate >= 20:
            return "Strong growth trajectory"
        if rate >= 10:
            return "Healthy growth"
        if rate >= 0:
            return "Slow growth - evaluate growth strategy"
        return "Revenue declining - urgent strategic review needed"

    def _interpret_current_ratio(self, ratio: float) -> str:
        if ratio >= 2:
            return "Strong liquidity position"
        if ratio >= 1.5:
            return "Healthy liquidity"
        if ratio >= 1:
            return "Adequate but tight liquidity"
        return "Liquidity concern - current liabilities exceed current assets"

    # ------------------------------------------------------------------
    # Formatting helpers
    # ------------------------------------------------------------------

    def _format_results(self, results: list[CalculationResult]) -> str:
        """Format a list of calculation results into readable text."""
        lines: list[str] = []
        for r in results:
            line = f"  {r.metric}: {r.formatted}"
            if r.interpretation:
                line += f" ({r.interpretation})"
            lines.append(line)
        return "\n".join(lines)
