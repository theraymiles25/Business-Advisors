"""Compensation Benchmarker Skill.

Compares each role's compensation against market rates for the relevant
geography and industry, flags retention risks from under-market pay,
identifies overpayment relative to scope, and recommends a compensation
philosophy aligned with business stage.
"""

from __future__ import annotations


class CompensationBenchmarker:
    """Benchmarks team compensation against market data and flags retention risk."""

    SKILL_NAME = "compensation_benchmarker"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for compensation benchmarking.

        Args:
            context: Formatted business and team profile text from the agent.

        Returns:
            A prompt string instructing the LLM to produce a structured
            compensation benchmark analysis.
        """
        return f"""\
Perform a compensation benchmarking analysis for the business described
below, comparing each role's total compensation against relevant market
data.

## COMPENSATION_BENCHMARK

Deliver the following sub-sections:

### 1. Market Rate Comparison Table
For each known role, provide estimated market ranges:
| Role / Title | Current Comp (if known) | Market Low | Market Mid | Market High | Position vs. Market | Retention Risk |

Use ranges appropriate for the business's geography, industry, and company
size. If current compensation data is not available, note it and still
provide the market range.

Retention Risk: low / moderate / high / critical.

### 2. Retention Risk Assessment
For each role flagged as moderate or higher retention risk:
- Explain the risk factors (below-market pay, high demand for the skill
  set, limited growth path, competitive pressure).
- Estimate the cost of turnover for this role (recruiting + onboarding +
  lost productivity), expressed as a multiple of annual salary.
- Recommend specific retention actions: compensation adjustment, title
  change, equity/profit-sharing, flexible arrangements, career-path
  development.

### 3. Overpayment Analysis
Identify any roles where compensation appears above market for the scope
and output expected:
- Explain why the pay may be high (historical raises, expanded scope that
  shrank, loyalty premium, etc.).
- Recommend whether to adjust scope upward to match pay or address the
  misalignment.

### 4. Compensation Philosophy Recommendation
Based on the business's stage, financial capacity, and talent needs,
recommend a compensation philosophy:
- **Lead**: pay above market to attract top talent (75th+ percentile).
- **Match**: pay at market median to stay competitive (50th percentile).
- **Lag**: pay below market, offset with equity, flexibility, or mission
  (25th-40th percentile).

Justify the recommendation and explain how it should vary by role criticality.

### 5. Total Rewards Strategy
Beyond base salary, recommend the optimal mix of:
- Variable pay (bonuses, commissions, profit-sharing).
- Equity or ownership participation.
- Benefits (health, retirement, PTO).
- Non-monetary rewards (flexibility, remote work, learning budget,
  title progression).

Tailor the mix to what is financially feasible and most valued by the
team profile.

### 6. Compensation Budget Impact
- Estimate the total annual cost of recommended compensation adjustments.
- Compare against available hiring budget and overall financial position.
- Prioritize adjustments by retention-risk severity and business impact.

### 7. Pay Equity Review
- Flag any potential pay-equity concerns across similar roles.
- Recommend a pay-equity audit process if warranted.

Use specific names, roles, and financial data from the context. State all
assumptions, especially around market-rate estimates.

---

BUSINESS CONTEXT:
{context}
"""
