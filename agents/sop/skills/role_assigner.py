"""Role Assigner Skill.

Maps each step of a process or SOP to specific roles using RACI methodology.
Identifies handoff points, single-points-of-failure, and cross-training
opportunities.
"""

from __future__ import annotations


class RoleAssigner:
    """Maps process steps to roles and identifies handoff points."""

    SKILL_NAME = "role_assigner"

    def get_prompt(self, context: str) -> str:
        """Return a prompt that assigns roles to every process step.

        Args:
            context: An SOP, process decomposition, or description of the
                workflow, along with business context that includes team
                structure, roles, and organizational information.

        Returns:
            A prompt string instructing the LLM to produce a comprehensive
            RACI assignment with handoff and risk analysis.
        """
        return f"""\
You are an organizational design and process management expert. Given the \
process or SOP information below, produce a comprehensive role assignment \
analysis.

## RACI_MATRIX

Create a full RACI matrix for every step in the process. Use this table \
format:

| Step # | Step Description | Responsible (R) | Accountable (A) | Consulted (C) | Informed (I) |
|--------|-----------------|-----------------|-----------------|---------------|--------------|

Rules:
1. Every step must have exactly **one** Accountable (A) role.
2. Every step must have at least **one** Responsible (R) role.
3. Use role titles (e.g., "Account Manager," "Project Lead," "Operations \
Coordinator"), not specific people's names.
4. If the context mentions specific team members, map them to role titles \
and provide a lookup table.
5. Mark steps that cross departmental boundaries with **[CROSS-DEPT]**.

## HANDOFF_ANALYSIS

For every point where work passes from one role to another, provide:

| Handoff # | From Role | To Role | Step Reference | Trigger | Deliverable | Risk Level |
|-----------|-----------|---------|----------------|---------|-------------|------------|

For each handoff:
- **Trigger**: What event or completion signals the handoff.
- **Deliverable**: What is passed (document, status update, artifact).
- **Risk Level**: High / Medium / Low -- based on how often this handoff \
fails or causes delays.

Add a brief paragraph for each high-risk handoff explaining **why** it \
is risky and a **mitigation strategy**.

## SINGLE_POINTS_OF_FAILURE

Identify every step where only one person (or one role with a single \
incumbent) can perform the work. For each:

| Step # | Step Description | Current Owner | Impact if Unavailable | Urgency |
|--------|-----------------|---------------|-----------------------|---------|

Impact should describe what happens to the process, the customer, and \
revenue if this person is sick, on vacation, or leaves the company.

## CROSS_TRAINING_PLAN

For each single-point-of-failure identified above, recommend:

| Step # | Primary Role | Backup Role | Training Method | Estimated Training Time | Priority |
|--------|-------------|-------------|-----------------|------------------------|----------|

Training methods should be specific:
- **Shadowing**: Backup observes primary for N sessions.
- **Paired execution**: Backup performs with primary supervising.
- **Documentation review**: Backup studies the SOP independently.
- **Hands-on practice**: Backup performs in a sandbox/test environment.
- **Certification**: Backup passes an assessment.

## WORKLOAD_DISTRIBUTION

Analyze the distribution of responsibilities across roles:

| Role | Total Steps (R) | Total Steps (A) | Estimated Time per Execution | Workload Assessment |
|------|-----------------|-----------------|------------------------------|---------------------|

Flag any roles that are:
- **Overloaded**: Responsible for a disproportionate share of steps.
- **Bottleneck**: Accountable for too many approval gates.
- **Underutilized**: Could absorb more responsibility.

## ROLE_RECOMMENDATIONS

Provide 3-5 actionable recommendations for improving role assignments, \
such as:
- Redistributing work to balance load.
- Creating new roles or merging existing ones.
- Establishing formal backup assignments.
- Adding or removing approval gates.
- Restructuring handoff protocols.

---

PROCESS / SOP INFORMATION AND TEAM CONTEXT:
{context}
"""
