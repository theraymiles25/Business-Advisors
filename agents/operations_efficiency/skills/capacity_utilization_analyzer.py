"""Capacity Utilization Analyzer Skill.

Analyzes how much of the business's available capacity (people, time,
infrastructure) is actively being used versus sitting idle, and identifies
opportunities to improve utilisation rates.
"""

from __future__ import annotations


class CapacityUtilizationAnalyzer:
    """Analyzes capacity usage vs. idle capacity across the business."""

    SKILL_NAME = "capacity_utilization_analyzer"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for capacity utilisation analysis.

        Args:
            context: Formatted business and financial profile text from the
                     agent, including team size, offerings, and financial data.

        Returns:
            A prompt string instructing the LLM to assess capacity usage
            and identify opportunities to improve utilisation.
        """
        return f"""\
Using the business information below, conduct a comprehensive
**Capacity Utilization Analysis**.  Assess how effectively the business
uses its available resources (people, time, tools, infrastructure) and
quantify idle capacity that represents untapped revenue potential.

Where exact utilisation data is not available, build well-reasoned
estimates from team size, revenue, offerings, and industry benchmarks.
State all assumptions clearly.

---

## CAPACITY_UTILIZATION

### Total Capacity Inventory

| Resource Type | Available Capacity | Unit of Measure | Notes |
|---------------|-------------------|-----------------|-------|
| Team Hours (Billable Staff) | X hrs/month | Hours | X people x Y hrs/wk x 4.33 wks |
| Team Hours (Non-Billable Staff) | X hrs/month | Hours | ... |
| Tool/Platform Capacity | ... | Seats / Transactions / Storage | ... |
| Physical Capacity | ... | Sq ft / Stations / Units | If applicable |

---

### Utilisation by Resource Type

#### People / Labor Capacity

| Role / Team Member | Available Hours/Month | Billable Hours/Month | Utilisation Rate | Target Rate | Gap |
|--------------------|----------------------|---------------------|-----------------|-------------|-----|
| ...                | X                    | X                   | X%              | X%          | +/- X% |

**Overall Labor Utilisation:** X%
**Industry Benchmark:** X%
**Gap to Benchmark:** +/- X percentage points

**Billable vs. Non-Billable Breakdown:**
- Billable/productive work: X%
- Internal projects: X%
- Admin/overhead: X%
- Idle/underutilised: X%

#### Tool & Platform Capacity

| Tool/Platform | Capacity (e.g., seats, API calls) | Actual Usage | Utilisation | Paying For | Waste |
|---------------|-----------------------------------|-------------|-------------|------------|-------|
| ...           | X                                 | X           | X%          | $X/mo      | $X/mo |

---

### Revenue Capacity Analysis

- **Theoretical maximum revenue/month:** $X
  (If all billable capacity were sold at current rates.)
- **Actual revenue/month:** $X
- **Revenue utilisation rate:** X%
- **Unrealised revenue potential:** $X/month ($X/year)

#### Revenue Capacity by Offering

| Offering | Max Units/Month | Actual Units/Month | Utilisation | Unrealised Revenue |
|----------|----------------|-------------------|-------------|-------------------|
| ...      | X              | X                 | X%          | $X/month          |

---

### Capacity Constraints vs. Idle Capacity

**Constraints** (areas where demand exceeds capacity):

| Constraint | Resource | Demand | Capacity | Overload % | Impact |
|-----------|----------|--------|----------|------------|--------|
| ...       | ...      | X      | X        | X%         | ...    |

**Idle Capacity** (areas where capacity exceeds demand):

| Idle Area | Resource | Capacity | Usage | Idle % | Cost of Idle | Opportunity |
|-----------|----------|----------|-------|--------|-------------|-------------|
| ...       | ...      | X        | X     | X%     | $X/mo       | ...         |

---

### Seasonality & Demand Patterns

- Are there predictable demand cycles (monthly, quarterly, seasonal)?
- Peak utilisation periods vs. valley periods
- How is capacity managed during peaks (overtime, contractors, waitlists)?
- How is idle capacity handled during valleys?

---

### Capacity Improvement Recommendations

| # | Recommendation | Current Rate | Target Rate | Revenue Impact | Method |
|---|---------------|-------------|-------------|----------------|--------|
| 1 | ...           | X%          | X%          | +$X/month      | ...    |

Categories of improvement:
- **Demand generation:** Marketing or sales to fill idle capacity.
- **Capacity smoothing:** Spreading demand more evenly over time.
- **Flexible resourcing:** Using contractors or part-time staff for peaks.
- **Offering mix adjustment:** Shifting toward offerings with better capacity fit.
- **Process improvement:** Reducing delivery time to serve more clients.
- **Tool right-sizing:** Downgrading unused capacity, upgrading constrained areas.

---

### Capacity Planning Outlook

Based on current trends:
- **Months until capacity constraint at current growth rate:** X
- **Most likely first constraint:** ...
- **Recommended hiring/investment trigger points**
- **Scalability assessment:** Can current operations handle 2x demand?
  If not, what breaks first?

---

BUSINESS CONTEXT:
{context}
"""
