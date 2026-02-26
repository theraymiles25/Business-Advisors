"""Time Allocation Analyzer Skill.

Analyzes how team time is distributed across activities, identifies
time sinks, and recommends rebalancing for higher-value work.
"""

from __future__ import annotations


class TimeAllocationAnalyzer:
    """Analyzes time distribution across the team and identifies time sinks."""

    SKILL_NAME = "time_allocation_analyzer"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for time allocation analysis.

        Args:
            context: Formatted business and financial profile text from the
                     agent, including team size and role information.

        Returns:
            A prompt string instructing the LLM to analyze how time is spent
            and where rebalancing can unlock capacity.
        """
        return f"""\
Using the business information below, conduct a detailed
**Time Allocation Analysis** for the team.  Where explicit time-tracking
data is not available, build a well-reasoned estimate based on business
type, team size, offerings, and operational context.

---

## TIME_ALLOCATION_ANALYSIS

### Team Time Budget

- **Total team members:** X
- **Assumed productive hours per person per week:** 40 (adjust if context
  suggests otherwise -- e.g., part-time staff, contractor hours)
- **Total available hours per week:** X
- **Total available hours per month:** X

---

### Time Distribution by Activity Category

| Activity Category | Est. Hours/Week | % of Total | Revenue-Generating? | Value Rating |
|-------------------|----------------|------------|---------------------|-------------|
| Client Delivery / Fulfillment | ... | ... | Yes | High |
| Sales & Business Development  | ... | ... | Yes | High |
| Marketing & Content           | ... | ... | Indirect | Medium |
| Admin & Operations            | ... | ... | No  | Low-Medium |
| Meetings (internal)           | ... | ... | No  | Low |
| Meetings (client)             | ... | ... | Yes | Medium-High |
| Email & Communication         | ... | ... | No  | Low |
| Planning & Strategy           | ... | ... | Indirect | Medium-High |
| Learning & Development        | ... | ... | Indirect | Medium |
| Tool Management / IT          | ... | ... | No  | Low |
| Other / Unaccounted           | ... | ... | ...  | ... |

**Value Rating** = how directly the activity contributes to revenue,
growth, or competitive advantage (High / Medium-High / Medium / Low-Medium / Low).

---

### Revenue-Generating vs. Non-Revenue Time

- **Revenue-generating hours/week:** X (Y% of total)
- **Support/overhead hours/week:** X (Y% of total)
- **Industry benchmark for this business type:** X%
- **Gap:** +/- X percentage points

---

### Time Sinks Identified

For each time sink:

| # | Activity / Task | Hours/Week | Root Cause | Can Be Reduced? | Reduction Method | Potential Hours Saved |
|---|----------------|------------|------------|-----------------|-----------------|----------------------|
| 1 | ...            | ...        | ...        | Yes/Partial/No  | ...             | ...                  |

Categorise time sinks:
- **Eliminable:** Adds no value and can be stopped entirely.
- **Automatable:** Repetitive and rule-based; a tool can handle it.
- **Delegatable:** Doesn't require senior expertise; can be shifted.
- **Reducible:** Still needed but can be done faster with better process.
- **Necessary Evil:** Required but watch for creep.

---

### Role-Level Analysis

For each role or team member type:

#### Role: <Name/Title>

- **Current time split:** Delivery X% / Admin Y% / Sales Z% / Other W%
- **Ideal time split:** Delivery X% / Admin Y% / Sales Z% / Other W%
- **Biggest time drain:** ...
- **Highest-value activity they should do more of:** ...
- **Activity they should stop or delegate:** ...

---

### Time Rebalancing Recommendations

Provide a prioritised list of changes:

| Priority | Change | Current State | Target State | Hours Freed/Week | Method |
|----------|--------|---------------|-------------|-----------------|--------|
| 1        | ...    | ...           | ...         | ...             | ...    |

---

### Capacity Unlocked

If all recommended changes are implemented:
- **Additional productive hours per week:** X
- **Revenue value of recovered time:** $X/month (based on effective rate)
- **Equivalent of hiring X additional FTEs**

---

BUSINESS CONTEXT:
{context}
"""
