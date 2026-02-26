"""Role Clarity Auditor Skill.

Evaluates whether each role in the organization has clearly defined
responsibilities, accountability boundaries, decision rights, and
success metrics -- then flags overlaps, gaps, and ambiguity.
"""

from __future__ import annotations


class RoleClarityAuditor:
    """Audits role definitions for clarity, overlap, and accountability gaps."""

    SKILL_NAME = "role_clarity_auditor"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for role-clarity auditing.

        Args:
            context: Formatted business and team profile text from the agent.

        Returns:
            A prompt string instructing the LLM to produce a structured
            role-clarity audit.
        """
        return f"""\
Conduct a thorough role-clarity audit for the business described below.

## ROLE_CLARITY_AUDIT

Deliver the following sub-sections:

### 1. Role Inventory
Create a table of every known role with columns:
| Role / Title | Person (if known) | Core Responsibilities | Decision Rights | Success Metrics | Clarity Score (1-5) |

If information is incomplete, fill what you can and mark unknowns.

### 2. Overlap Analysis
- Identify any pairs of roles whose responsibilities overlap significantly.
- For each overlap, specify the conflicting area and recommend which role
  should own it.

### 3. Accountability Gaps
- List business functions or outcomes that have no clear owner.
- Assess the risk level of each gap (critical / high / medium / low).
- Recommend who should own each unowned area.

### 4. "Wearing Too Many Hats" Assessment
- Flag individuals whose role scope is unreasonably broad.
- List the distinct functional areas they cover.
- Recommend which responsibilities to carve out and reassign.

### 5. Role Definition Quality
For each role, rate the quality of its current definition:
- **Well-defined**: clear scope, measurable outcomes, understood by all.
- **Partially defined**: some clarity but missing decision rights or metrics.
- **Poorly defined**: vague, overlapping, or undocumented.
- **Undefined**: role exists in practice but has no formal definition.

### 6. Revised Role Definitions (Top 3 Priority)
For the three roles most in need of clarity, provide a suggested
role-definition template:
- **Role Title**
- **Reports To**
- **Core Responsibilities** (5-7 bullet points)
- **Decision Rights** (what this person can decide without escalation)
- **Key Metrics / KPIs** (how success is measured)
- **Interfaces** (which other roles they collaborate with most)

Use specific names and roles from the context wherever possible. Where
data is incomplete, state assumptions and flag what additional information
would improve the audit.

---

BUSINESS CONTEXT:
{context}
"""
