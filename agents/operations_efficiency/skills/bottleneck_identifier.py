"""Bottleneck Identifier Skill.

Analyzes operational workflows for delays, redundancies, manual steps,
and constraints that limit throughput, quality, or scalability.
"""

from __future__ import annotations


class BottleneckIdentifier:
    """Identifies and prioritises operational bottlenecks across workflows."""

    SKILL_NAME = "bottleneck_identifier"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for bottleneck identification.

        Args:
            context: Formatted business and financial profile text from the
                     agent, including workflow maps and prior findings.

        Returns:
            A prompt string instructing the LLM to identify, quantify, and
            prioritise bottlenecks across the business's operations.
        """
        return f"""\
Using the business information and workflow context below, conduct a
thorough **Bottleneck Analysis** across all operational processes.

Apply the Theory of Constraints methodology: identify the single most
limiting constraint in each workflow, then assess system-wide constraints
that affect multiple workflows.

---

## BOTTLENECK_IDENTIFICATION

### Per-Workflow Bottlenecks

For EACH core workflow, identify every bottleneck:

#### Workflow: <Name>

| # | Bottleneck | Root Cause | Type | Severity | Impact (hrs/wk) | Cost Impact ($/mo) |
|---|-----------|------------|------|----------|-----------------|-------------------|
| 1 | ...       | ...        | ...  | Critical/High/Med/Low | ... | ...        |

**Type** categories:
- **Capacity** -- insufficient people, compute, or physical resources
- **Skill** -- team lacks expertise for efficient execution
- **Tool** -- missing, inadequate, or poorly integrated technology
- **Process** -- poorly designed steps, unnecessary approvals, rework loops
- **Information** -- missing data, unclear requirements, poor handoffs
- **Dependency** -- waiting on external parties, other teams, or prior steps

For each bottleneck provide:
1. **Detailed Description:** What exactly is happening and where in the flow.
2. **Root Cause Analysis:** Use 5-Whys or Fishbone reasoning to get to the
   true root cause, not just the symptom.
3. **Quantified Impact:**
   - Hours lost per week/month
   - Dollar cost (labor, opportunity cost, rework)
   - Customer experience impact (delays, errors, dissatisfaction)
4. **Current Workarounds:** What the team does today to cope.
5. **Cascading Effects:** How this bottleneck impacts downstream workflows.

---

### System-Wide Bottlenecks

Identify bottlenecks that span multiple workflows:
- Shared resource constraints (people or tools used across workflows)
- Information silos that create delays in multiple processes
- Approval chains that gate multiple workflows
- Technology limitations affecting the whole operation

---

### Redundancy & Waste Analysis

Identify non-bottleneck waste:
- **Duplicate Work:** Same task performed in multiple places.
- **Over-Processing:** Steps that add effort but no value.
- **Waiting Time:** Idle time between steps.
- **Unnecessary Motion:** Excessive context-switching or tool-switching.
- **Defects/Rework:** Errors that require correction loops.
- **Unused Talent:** Skilled people doing low-value tasks.

---

### Bottleneck Priority Matrix

| Rank | Bottleneck | Workflow(s) | Impact Score (1-10) | Ease of Fix (1-10) | Priority Score | Recommended Action |
|------|-----------|-------------|--------------------|--------------------|----------------|-------------------|
| 1    | ...       | ...         | ...                | ...                | ...            | ...               |

**Priority Score** = Impact Score x Ease of Fix (higher = fix first).

---

### Constraint Resolution Roadmap

For the top 5 bottlenecks, provide a resolution plan:
1. **Immediate relief** (what can be done this week)
2. **Short-term fix** (what can be done this month)
3. **Permanent solution** (what eliminates the root cause)
4. **Expected improvement** after resolution (quantified)

---

BUSINESS CONTEXT:
{context}
"""
