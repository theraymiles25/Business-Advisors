from __future__ import annotations


class ProfitabilityMapper:
    """Calculates profit margin per individual product or service offering.

    This skill generates a focused prompt that instructs the LLM to compute
    gross and net profitability for each offering, rank them, and identify
    which offerings are creating value versus consuming it.
    """

    def get_prompt(self, context: str) -> str:
        """Build a per-offering profitability analysis prompt.

        Args:
            context: Pre-formatted string containing the business profile,
                financial profile, and any relevant prior report data.

        Returns:
            A prompt string ready to be sent to the LLM via
            ``BaseAgent.call_skill()``.
        """
        return f"""\
You are a profitability analyst specializing in small/medium business \
portfolio analysis. Using the context provided below, produce a detailed \
per-offering profitability map.

## Required Analysis

### 1. Offering Inventory
- List every product and service the business offers.
- For each offering, note: type (product/service/hybrid), pricing model, \
stated price point, and revenue contribution percentage if available.

### 2. Revenue Attribution
- Attribute total revenue to each offering based on available data.
- Where exact data is unavailable, estimate based on stated contribution \
percentages, pricing, and customer segments.
- Present as a table: Offering | Annual Revenue | % of Total Revenue.

### 3. Direct Cost Estimation
- For each offering, estimate the direct costs (cost of goods sold or \
cost of service delivery):
  - **Products**: materials, manufacturing, shipping, fulfillment.
  - **Services**: direct labor hours, specialized tools, delivery costs.
- Present as a table: Offering | Annual Revenue | Direct Costs | Gross \
Profit | Gross Margin %.

### 4. Fully-Loaded Profitability
- Allocate overhead costs (rent, admin, technology, marketing) across \
offerings using a reasonable allocation method.
- Calculate the fully-loaded profit margin for each offering.
- Present as a table: Offering | Revenue | Direct Costs | Allocated \
Overhead | Net Profit | Net Margin %.

### 5. Profitability Ranking
- Rank all offerings from most to least profitable (by net margin %).
- Classify each offering into one of four quadrants:
  - **Star**: High revenue, high margin
  - **Cash Cow**: Moderate/high revenue, moderate margin
  - **Question Mark**: Low revenue, high margin (growth potential)
  - **Underperformer**: Low margin or negative profitability

### 6. Contribution Margin Analysis
- For variable-cost-heavy offerings, calculate the contribution margin \
(revenue minus variable costs).
- Identify which offerings contribute most to covering fixed costs.
- Determine if any offerings fail to cover even their variable costs \
(candidates for repricing or elimination).

### 7. Strategic Recommendations
- Identify 2-3 offerings to invest in or expand (highest ROI potential).
- Identify any offerings that should be repriced, restructured, or sunset.
- Suggest specific margin improvement targets for underperforming offerings.

Use dollar amounts and percentages wherever possible. Where data is missing, \
state assumptions clearly and mark values as estimates.

---

{context}
"""
