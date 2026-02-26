from __future__ import annotations
from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum


class ExpenseCategory(str, Enum):
    FIXED = "fixed"
    VARIABLE = "variable"


class ExpensePriority(str, Enum):
    ESSENTIAL = "essential"
    DISCRETIONARY = "discretionary"


class RevenueStream(BaseModel):
    name: str
    description: str = ""
    annual_revenue: Optional[float] = None
    monthly_revenue: Optional[float] = None
    growth_trend: str = ""  # growing, stable, declining
    contribution_pct: Optional[float] = None
    margin_pct: Optional[float] = None
    associated_offering: str = ""
    notes: str = ""


class Expense(BaseModel):
    name: str
    category: ExpenseCategory
    priority: ExpensePriority
    monthly_amount: Optional[float] = None
    annual_amount: Optional[float] = None
    notes: str = ""


class ClientRevenue(BaseModel):
    client_name: str
    annual_revenue: Optional[float] = None
    pct_of_total: Optional[float] = None
    tenure_years: Optional[float] = None
    risk_level: str = ""  # low, medium, high


class FinancialRatios(BaseModel):
    gross_margin_pct: Optional[float] = None
    net_margin_pct: Optional[float] = None
    operating_margin_pct: Optional[float] = None
    current_ratio: Optional[float] = None
    quick_ratio: Optional[float] = None
    debt_to_equity: Optional[float] = None
    revenue_per_employee: Optional[float] = None
    cac: Optional[float] = None  # Customer acquisition cost
    ltv: Optional[float] = None  # Lifetime value
    ltv_to_cac_ratio: Optional[float] = None


class FinancialProfile(BaseModel):
    # Revenue
    annual_revenue: Optional[float] = None
    monthly_revenue: Optional[float] = None
    revenue_streams: list[RevenueStream] = Field(default_factory=list)
    revenue_growth_rate_pct: Optional[float] = None

    # Expenses
    annual_expenses: Optional[float] = None
    monthly_expenses: Optional[float] = None
    monthly_burn_rate: Optional[float] = None
    expenses: list[Expense] = Field(default_factory=list)

    # Profitability
    annual_profit: Optional[float] = None
    monthly_profit: Optional[float] = None
    profit_margin_pct: Optional[float] = None
    gross_margin_pct: Optional[float] = None

    # Cash position
    cash_reserves: Optional[float] = None
    cash_runway_months: Optional[float] = None
    monthly_cashflow: Optional[float] = None
    accounts_receivable: Optional[float] = None
    accounts_payable: Optional[float] = None

    # Revenue concentration
    top_clients: list[ClientRevenue] = Field(default_factory=list)
    pct_revenue_from_top_client: Optional[float] = None
    pct_revenue_from_top_5_clients: Optional[float] = None

    # Ratios
    ratios: Optional[FinancialRatios] = None

    # Pricing
    average_deal_size: Optional[float] = None
    average_revenue_per_customer: Optional[float] = None
    payment_terms: str = ""
    pricing_model: str = ""

    # Investment capacity
    available_budget_for_growth: Optional[float] = None
    available_budget_for_marketing: Optional[float] = None
    available_budget_for_hiring: Optional[float] = None

    # Debt
    total_debt: Optional[float] = None
    monthly_debt_service: Optional[float] = None

    # Break-even
    break_even_monthly_revenue: Optional[float] = None
    break_even_units: Optional[int] = None

    additional_notes: str = ""

    def get_fixed_expenses(self) -> list[Expense]:
        return [e for e in self.expenses if e.category == ExpenseCategory.FIXED]

    def get_variable_expenses(self) -> list[Expense]:
        return [e for e in self.expenses if e.category == ExpenseCategory.VARIABLE]

    def get_total_monthly_fixed(self) -> float:
        return sum(e.monthly_amount or 0 for e in self.get_fixed_expenses())

    def get_total_monthly_variable(self) -> float:
        return sum(e.monthly_amount or 0 for e in self.get_variable_expenses())
