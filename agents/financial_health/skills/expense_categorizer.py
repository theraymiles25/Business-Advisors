from __future__ import annotations


class ExpenseCategorizer:
    """Breaks down expenses into fixed vs variable, essential vs discretionary,
    and maps cost allocation per service or product.

    This skill generates a focused prompt that instructs the LLM to perform
    a granular expense analysis, identifying cost structure, optimization
    opportunities, and per-offering cost attribution.
    """

    def get_prompt(self, context: str) -> str:
        """Build an expense-categorization-focused analysis prompt.

        Args:
            context: Pre-formatted string containing the business profile,
                financial profile, and any relevant prior report data.

        Returns:
            A prompt string ready to be sent to the LLM via
            ``BaseAgent.call_skill()``.
        """
        return f"""\
You are a cost management specialist analyzing a small/medium business's \
expense structure. Using the context provided below, produce a detailed \
expense categorization and analysis.

## Required Analysis

### 1. Fixed vs. Variable Expense Classification
- List every known expense and classify it as **Fixed** or **Variable**.
- For each expense, provide the monthly and/or annual amount if available.
- Calculate total fixed costs and total variable costs.
- Compute the fixed-to-variable ratio and assess whether it is healthy for \
the business's industry and stage.

### 2. Essential vs. Discretionary Classification
- Re-classify the same expenses as **Essential** (required to operate) or \
**Discretionary** (can be reduced or eliminated without halting operations).
- For discretionary expenses, estimate how much could be saved if each were \
reduced by 50% or eliminated entirely.
- Rank discretionary expenses by ease of reduction.

### 3. Expense Category Breakdown
Group all expenses into standard categories and calculate the percentage \
of total expenses each category represents:
- **People** (salaries, benefits, contractors, freelancers)
- **Facilities** (rent, utilities, maintenance)
- **Technology** (software, hardware, hosting, SaaS subscriptions)
- **Marketing & Sales** (advertising, events, tools, commissions)
- **Professional Services** (legal, accounting, consulting)
- **Cost of Goods / Service Delivery** (materials, direct labor, fulfillment)
- **Debt Service** (loan payments, interest)
- **Insurance & Compliance**
- **Other / Miscellaneous**

Present this as a table with columns: Category | Monthly | Annual | % of Total.

### 4. Cost Allocation per Service / Product
- Map expenses to individual offerings (products or services) as precisely \
as possible.
- Identify shared/overhead costs and propose a fair allocation method \
(e.g., revenue-weighted, headcount-weighted).
- For each offering, estimate its fully-loaded cost (direct + allocated overhead).

### 5. Expense Trend Assessment
- Identify any expenses that appear disproportionately high or low for the \
business size and industry.
- Flag expenses growing faster than revenue.
- Note any missing expense categories that a business of this type typically has.

### 6. Optimization Opportunities
- Identify the top 3-5 expense reduction opportunities with estimated savings.
- Assess the risk of each reduction (impact on revenue, quality, or operations).
- Prioritize by savings amount and ease of implementation.

Use dollar amounts and percentages wherever possible. Where data is missing, \
state assumptions clearly and mark values as estimates.

---

{context}
"""
