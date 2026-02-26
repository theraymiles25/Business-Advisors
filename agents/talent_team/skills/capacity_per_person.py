"""Capacity Per Person Skill.

Evaluates workload distribution across the team to identify who is
overloaded, who is underutilized, and where rebalancing or additional
headcount is needed.
"""

from __future__ import annotations


class CapacityPerPerson:
    """Assesses per-person workload, utilization, and burnout risk."""

    SKILL_NAME = "capacity_per_person"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for capacity analysis.

        Args:
            context: Formatted business and team profile text from the agent.

        Returns:
            A prompt string instructing the LLM to produce a structured
            capacity-per-person analysis.
        """
        return f"""\
Evaluate the workload and capacity utilization of each team member (or
role) for the business described below.

## CAPACITY_ANALYSIS

Deliver the following sub-sections:

### 1. Capacity Overview Table
Create a table for each known team member or role:
| Person / Role | Primary Responsibilities | Est. Weekly Hours | Utilization (%) | Status |

Status values:
- **Overloaded** (> 110% utilization, sustained)
- **At capacity** (90-110%)
- **Healthy** (70-90%)
- **Underutilized** (< 70%)

If exact hours are unknown, estimate based on role scope and team size.
State all assumptions.

### 2. Overload Analysis
For each overloaded individual:
- List the specific tasks or projects driving the overload.
- Estimate the degree of overcommitment (hours over capacity).
- Assess burnout risk: imminent / elevated / moderate.
- Identify the business impact if this person burns out or leaves.

### 3. Underutilization Analysis
For each underutilized individual:
- Assess whether the underutilization is due to:
  - Insufficient work volume.
  - Skills mismatch (capable but assigned low-value tasks).
  - Poor task routing or visibility.
  - Role designed too narrowly.
- Recommend how to increase their productive utilization.

### 4. Workload Distribution Heatmap
Provide a qualitative heatmap of workload across key business functions:
| Function | Primary Owner | Backup | Load Level (light / moderate / heavy / critical) |

Highlight functions with no backup coverage.

### 5. Seasonal or Cyclical Patterns
- Identify any known or likely seasonal peaks and troughs in workload.
- Recommend how to manage capacity during peak periods (temp staff,
  cross-training, workload shifting).

### 6. Headcount Needs Assessment
Based on the capacity analysis:
- Identify roles where a new hire is justified by sustained overload.
- Estimate the priority and timing for each potential hire.
- Suggest whether full-time, part-time, or contractor is most appropriate.

### 7. Rebalancing Recommendations
Provide 3-5 specific actions to improve workload distribution:
- Task reassignments between existing team members.
- Process improvements that reduce unnecessary work.
- Tool or automation investments that free up capacity.

Use specific names and roles from the context. State assumptions for any
estimated figures.

---

BUSINESS CONTEXT:
{context}
"""
