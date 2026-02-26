"""Workflow Mapper Skill.

Maps operational workflows end-to-end with time estimates, handoff points,
automation levels, and pain points for each step in the process.
"""

from __future__ import annotations


class WorkflowMapper:
    """Maps core business workflows with step-by-step detail and timing."""

    SKILL_NAME = "workflow_mapper"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for mapping operational workflows.

        Args:
            context: Formatted business and financial profile text from the
                     agent, including prior report findings when available.

        Returns:
            A prompt string instructing the LLM to produce a comprehensive
            workflow map for all core operational processes.
        """
        return f"""\
Analyze the business information below and produce a comprehensive
**Operational Workflow Map** covering every core process that drives
revenue, serves customers, or keeps the business running.

---

For EACH workflow identified, provide the following structured output:

## WORKFLOW_MAP

### 1. Workflow: <Name>

**Purpose:** Why this workflow exists and what outcome it produces.
**Trigger:** What event or input starts this workflow.
**Output:** The deliverable or result when the workflow completes.
**Frequency:** How often this workflow runs (daily, per-client, weekly, etc.).

#### Steps

| Step # | Step Name | Owner/Role | Estimated Time | Automation Level | Tools Used |
|--------|-----------|------------|----------------|------------------|------------|
| 1      | ...       | ...        | ...            | Manual / Semi / Full | ...   |
| 2      | ...       | ...        | ...            | ...              | ...        |

- **Total Cycle Time:** Estimated end-to-end duration.
- **Handoff Points:** Where work passes between people, teams, or systems.
  Flag each handoff with a risk level (Low / Medium / High) based on
  likelihood of delay or error.
- **Pain Points:** Known or inferred friction in this workflow.
- **Failure Modes:** What can go wrong and how often it likely occurs.
- **Rework Rate:** Estimated percentage of times the workflow requires
  rework or correction.

Repeat for every major workflow (aim for 4-8 workflows depending on
business complexity).

---

After mapping all workflows, provide:

### Workflow Portfolio Summary

| Workflow | Cycle Time | Automation % | Handoffs | Risk Level | Priority to Optimise |
|----------|-----------|--------------|----------|------------|---------------------|
| ...      | ...       | ...          | ...      | ...        | ...                 |

### Cross-Workflow Dependencies
Identify where workflows depend on each other, share resources, or
create sequencing constraints.  Flag any circular dependencies or
resource contention issues.

### Workflow Maturity Assessment
Rate the overall maturity of the business's workflow management:
- **Documentation:** Are processes documented? (None / Partial / Complete)
- **Consistency:** Are processes followed the same way each time? (Ad-hoc / Mostly / Always)
- **Measurement:** Are cycle times and quality tracked? (None / Informal / Formal)
- **Improvement:** Is there a process for improving processes? (None / Reactive / Proactive)

---

BUSINESS CONTEXT:
{context}
"""
