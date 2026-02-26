from __future__ import annotations


class PricingOptimizer:
    """Identifies underpriced offerings based on value delivered, cost structure,
    and market rates.

    This skill generates a focused prompt that instructs the LLM to evaluate
    current pricing against multiple benchmarks and recommend specific
    adjustments with projected revenue impact.
    """

    def get_prompt(self, context: str) -> str:
        """Build a pricing-optimization-focused analysis prompt.

        Args:
            context: Pre-formatted string containing the business profile,
                financial profile, and any relevant prior report data.

        Returns:
            A prompt string ready to be sent to the LLM via
            ``BaseAgent.call_skill()``.
        """
        return f"""\
You are a pricing strategist specializing in small/medium business revenue \
optimization. Using the context provided below, perform a comprehensive \
pricing assessment and identify optimization opportunities.

## Required Analysis

### 1. Current Pricing Overview
- List every offering with its current pricing model and price point.
- Classify each pricing model: hourly, project-based, retainer, subscription, \
per-unit, tiered, value-based, or other.
- Note any bundled pricing, discounts, or promotional rates.

### 2. Cost-Based Price Floor
For each offering:
- Calculate the minimum viable price (direct costs + allocated overhead + \
minimum acceptable margin).
- Compare the current price to the cost-based floor.
- Flag any offerings priced below or dangerously close to their cost floor.

Present as a table:
Offering | Current Price | Cost Floor | Margin Above Floor | Status

### 3. Value-Based Pricing Assessment
For each offering:
- Estimate the value delivered to the customer (revenue generated, costs saved, \
time saved, risk reduced, or strategic advantage gained).
- Calculate the value-to-price ratio (value delivered / price charged).
- Identify offerings where the value-to-price ratio is significantly above \
3:1 (indicating potential underpricing).
- Note any offerings where perceived value may be lower than price (overpricing risk).

### 4. Market Rate Comparison
For each offering:
- Estimate the typical market rate range for comparable products/services \
in the stated industry and geographic area.
- Position the current price within the market range: below average, average, \
above average, premium.
- Identify offerings priced more than 20% below the market midpoint.

Present as a table:
Offering | Current Price | Market Low | Market Mid | Market High | Position

### 5. Pricing Model Fitness
- Assess whether the current pricing model is optimal for each offering:
  - Does hourly billing leave money on the table for high-value deliverables?
  - Would project-based or value-based pricing capture more value?
  - Are there recurring revenue opportunities not being exploited (retainers, \
  subscriptions)?
- Recommend alternative pricing models where appropriate.

### 6. Price Elasticity Estimation
- For each offering, estimate the likely demand sensitivity to a price increase:
  - **Low elasticity** (essential, unique, high switching costs) -- can increase \
  10-20% with minimal churn.
  - **Moderate elasticity** -- 5-10% increase feasible.
  - **High elasticity** (commodity, many alternatives) -- price increases risky.
- Identify which offerings have the most pricing headroom.

### 7. Revenue Impact Projections
Model the revenue impact of recommended price adjustments:
- For each offering with a recommended price change, calculate:
  - New annual revenue (assuming no demand change).
  - Conservative estimate (accounting for estimated demand change).
  - Incremental annual revenue gain.
- Calculate the total portfolio revenue uplift from all recommended changes.

### 8. Implementation Recommendations
- Rank pricing changes by priority (highest impact, lowest risk first).
- Suggest a rollout approach for each change:
  - Immediate adjustment vs. gradual increase.
  - New clients first vs. across the board.
  - Grandfathering strategies for existing clients.
- Provide specific language or framing for communicating price increases \
to clients.
- Recommend a pricing review cadence (quarterly, semi-annually, or annually).

Use dollar amounts and percentages wherever possible. Where market data is \
unavailable, state assumptions clearly and mark values as estimates.

---

{context}
"""
