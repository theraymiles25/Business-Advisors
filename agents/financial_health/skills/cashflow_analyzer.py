from __future__ import annotations


class CashflowAnalyzer:
    """Models cash flow patterns, identifies seasonal gaps, and calculates runway.

    This skill generates a focused prompt that instructs the LLM to analyze
    the business's cash flow dynamics, including inflow/outflow timing,
    seasonal variation, working capital needs, and cash runway under
    different scenarios.
    """

    def get_prompt(self, context: str) -> str:
        """Build a cash-flow-focused analysis prompt.

        Args:
            context: Pre-formatted string containing the business profile,
                financial profile, and any relevant prior report data.

        Returns:
            A prompt string ready to be sent to the LLM via
            ``BaseAgent.call_skill()``.
        """
        return f"""\
You are a cash flow specialist analyzing a small/medium business. Using the \
context provided below, produce a detailed cash flow analysis covering every \
item listed.

## Required Analysis

### 1. Cash Inflow Analysis
- Enumerate all cash inflow sources (revenue streams, interest, other income).
- Estimate monthly inflow amounts where data permits.
- Identify the timing of inflows (e.g., payment terms, billing cycles).
- Flag any lumpy or irregular inflow patterns.

### 2. Cash Outflow Analysis
- List all recurring outflows (payroll, rent, subscriptions, loan payments, \
taxes, insurance, vendor payments).
- Separate outflows into committed (non-negotiable) and discretionary.
- Note any large one-time or seasonal outflows.

### 3. Net Cash Flow Pattern
- Calculate estimated net monthly cash flow (inflows minus outflows).
- Identify months or periods that are likely cash-negative.
- Describe the overall cash flow trajectory (improving, stable, deteriorating).

### 4. Seasonal / Cyclical Gaps
- Identify any seasonal patterns in the business's industry or stated data.
- Flag months where cash reserves may dip below a safe threshold.
- Suggest a minimum cash buffer amount and justify it.

### 5. Cash Runway Calculation
- **Current runway**: Cash reserves divided by monthly burn rate (months).
- **Stress scenario**: Runway if revenue drops 25%.
- **Growth scenario**: Runway if the business invests its stated growth budget.
- Classify runway health: Critical (< 2 months), Cautionary (2-4 months), \
Adequate (4-6 months), Strong (6-12 months), Excellent (12+ months).

### 6. Working Capital Assessment
- Evaluate accounts receivable vs. accounts payable balance.
- Estimate the cash conversion cycle if data is available.
- Identify working capital risks (e.g., slow-paying clients, upfront costs).

### 7. Recommendations
- Provide 2-4 actionable recommendations to improve cash flow.
- Each recommendation should include expected impact and implementation effort.

Use dollar amounts and percentages wherever possible. Where data is missing, \
state your assumptions clearly and mark values as estimates.

---

{context}
"""
