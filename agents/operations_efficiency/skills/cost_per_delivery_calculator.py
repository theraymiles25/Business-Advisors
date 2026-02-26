"""Cost Per Delivery Calculator Skill.

Calculates the fully loaded cost to deliver each service or product,
including direct labor, tools, overhead allocation, and margin analysis.
"""

from __future__ import annotations


class CostPerDeliveryCalculator:
    """Calculates the true cost to deliver each service/product offering."""

    SKILL_NAME = "cost_per_delivery_calculator"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for cost-per-delivery analysis.

        Args:
            context: Formatted business and financial profile text from the
                     agent, including offerings and financial data.

        Returns:
            A prompt string instructing the LLM to calculate the fully
            loaded delivery cost for each offering.
        """
        return f"""\
Using the business information below, calculate the **fully loaded cost
to deliver** each service or product the business offers.  Where exact
cost data is not available, build reasonable estimates based on team size,
pricing, industry norms, and operational context.  Clearly state all
assumptions.

---

## COST_PER_DELIVERY

### Methodology

Explain the cost allocation approach used:
- **Direct costs:** Labor, materials, and tools directly tied to delivery.
- **Indirect costs:** Overhead allocated proportionally (rent, utilities,
  admin, insurance, general software, etc.).
- **Allocation basis:** How overhead is distributed across offerings
  (by revenue share, time spent, headcount, or other method).

---

### Cost Breakdown by Offering

For EACH service or product:

#### Offering: <Name>

**Unit of Delivery:** What constitutes one unit (e.g., one project,
one month of retainer, one product shipped, one hour of consulting).

| Cost Component | Category | Est. Cost per Unit | Notes / Assumptions |
|----------------|----------|-------------------|---------------------|
| Direct Labor   | Direct   | $X                | X hours @ $Y/hr (fully loaded) |
| Tools/Software | Direct   | $X                | Pro-rated cost of tools used |
| Materials/Supplies | Direct | $X              | ...                 |
| Subcontractor/Freelancer | Direct | $X        | ...                 |
| Overhead Allocation | Indirect | $X           | Based on X% of total overhead |
| **Total Cost per Unit** | | **$X**            | |

**Revenue per Unit:** $X
**Gross Margin per Unit:** $X (Y%)
**Contribution Margin:** $X after variable costs

---

### Offering Profitability Comparison

| Offering | Revenue/Unit | Cost/Unit | Gross Margin | Margin % | Volume/Month | Monthly Profit Contribution |
|----------|-------------|-----------|-------------|----------|-------------|---------------------------|
| ...      | $X          | $X        | $X          | X%       | X           | $X                        |

---

### Labor Cost Analysis

| Role | Fully Loaded Hourly Rate | % Time on Delivery | Effective Delivery Rate |
|------|-------------------------|-------------------|------------------------|
| ...  | $X/hr                   | X%                | $X/hr                  |

**Fully loaded rate** includes: salary/wage, benefits, taxes, PTO,
training, and overhead allocation.

---

### Overhead Allocation Detail

| Overhead Item | Monthly Cost | Allocation Method | % to Offering A | % to Offering B | ... |
|---------------|-------------|-------------------|----------------|----------------|-----|
| ...           | $X          | ...               | X%             | X%             | ... |

**Total monthly overhead:** $X
**Overhead as % of revenue:** X%

---

### Margin Improvement Opportunities

| # | Opportunity | Current Margin | Target Margin | Method | Impact |
|---|------------|---------------|--------------|--------|--------|
| 1 | ...        | X%            | X%           | ...    | +$X/mo |

Consider:
- Reducing delivery time (process improvement, automation)
- Adjusting pricing to reflect true cost
- Shifting to higher-margin offerings
- Reducing tool costs per delivery
- Improving labour utilisation rates

---

### Break-Even Analysis per Offering

| Offering | Fixed Costs Allocated/Month | Contribution Margin/Unit | Break-Even Units/Month | Current Volume | Above/Below Break-Even |
|----------|---------------------------|-------------------------|----------------------|----------------|----------------------|
| ...      | $X                        | $X                      | X                    | X              | +X / -X units        |

---

### Key Insights

- Which offering is most profitable per unit?
- Which offering has the highest total profit contribution?
- Are any offerings below break-even?
- Where is the biggest margin improvement opportunity?
- What pricing adjustments are warranted by the cost analysis?

---

BUSINESS CONTEXT:
{context}
"""
