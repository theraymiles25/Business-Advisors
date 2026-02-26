from __future__ import annotations


class BreakEvenCalculator:
    """Calculates break-even point per offering and for the business overall.

    This skill generates a focused prompt that instructs the LLM to compute
    break-even thresholds in both revenue and units, perform sensitivity
    analysis, and provide margin-of-safety metrics.
    """

    def get_prompt(self, context: str) -> str:
        """Build a break-even-focused analysis prompt.

        Args:
            context: Pre-formatted string containing the business profile,
                financial profile, and any relevant prior report data.

        Returns:
            A prompt string ready to be sent to the LLM via
            ``BaseAgent.call_skill()``.
        """
        return f"""\
You are a financial analyst specializing in break-even and cost-volume-profit \
analysis for small/medium businesses. Using the context provided below, \
perform a thorough break-even analysis.

## Required Analysis

### 1. Company-Wide Break-Even
- **Total Fixed Costs**: Sum all fixed monthly/annual costs.
- **Average Contribution Margin Ratio**: (Revenue - Total Variable Costs) / Revenue.
- **Break-Even Revenue**: Fixed Costs / Contribution Margin Ratio.
- **Break-Even per Month**: Monthly fixed costs / contribution margin ratio.
- Express the break-even point as:
  - Annual revenue required
  - Monthly revenue required
  - Number of customers/clients required (if average deal size is known)
- Compare break-even revenue to actual revenue and state the **margin of safety** \
as both a dollar amount and a percentage.

### 2. Per-Offering Break-Even
For each product or service:
- Estimate the unit price (or average engagement value for services).
- Estimate the variable cost per unit (or per engagement).
- Calculate the contribution margin per unit.
- Calculate break-even units: Allocated Fixed Costs / Contribution Margin per Unit.
- If the offering is a service billed hourly or by project, express break-even \
in terms of billable hours or projects per month.

Present as a table:
Offering | Price | Variable Cost | Contribution Margin | Allocated Fixed Costs | \
Break-Even Units | Current Units | Margin of Safety

### 3. Sensitivity Analysis
Model how break-even changes under these scenarios:
- **Price increase of 10%**: New break-even units and revenue.
- **Price decrease of 10%**: New break-even units and revenue.
- **Fixed costs increase by 15%** (e.g., new hire or office expansion).
- **Variable costs increase by 10%** (e.g., supplier price increase).
- **Revenue mix shift**: If the highest-margin offering grows 20% while \
the lowest-margin shrinks 20%.

### 4. Time-to-Break-Even for New Initiatives
If the business has stated growth plans or new offerings:
- Estimate the additional fixed and variable costs.
- Calculate time-to-break-even for each initiative.
- Assess whether the current cash reserves can fund the gap period.

### 5. Risk Assessment
- Identify the offerings closest to their break-even point (smallest margin \
of safety).
- Flag any offerings operating below break-even.
- Assess the overall business vulnerability: what revenue decline percentage \
would push the business below break-even?

### 6. Recommendations
- Provide 2-3 specific actions to improve the margin of safety.
- Suggest target break-even reduction goals (in revenue or units).
- Prioritize by impact and feasibility.

Use dollar amounts, percentages, and unit counts wherever possible. Where \
data is missing, state assumptions clearly and mark values as estimates.

---

{context}
"""
