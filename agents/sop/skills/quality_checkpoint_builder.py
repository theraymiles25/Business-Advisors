"""Quality Checkpoint Builder Skill.

Analyzes a process or SOP and inserts quality control checkpoints and
approval gates at critical junctures. Defines acceptance criteria,
responsible parties, and failure-handling procedures for each checkpoint.
"""

from __future__ import annotations


class QualityCheckpointBuilder:
    """Adds QC checkpoints and approval gates into SOPs."""

    SKILL_NAME = "quality_checkpoint_builder"

    def get_prompt(self, context: str) -> str:
        """Return a prompt that builds quality checkpoints for a process.

        Args:
            context: An SOP document, process decomposition, or workflow
                description. Should include enough detail about each step
                to identify where quality verification is needed.

        Returns:
            A prompt string instructing the LLM to define quality
            checkpoints, acceptance criteria, and failure handling.
        """
        return f"""\
You are a quality management specialist with expertise in process control, \
inspection design, and defect prevention. Given the process or SOP below, \
design a comprehensive quality checkpoint framework.

## CHECKPOINT_INVENTORY

Identify every point in the process where a quality check should occur. \
For each checkpoint, provide:

| CP # | Checkpoint Name | After Step # | Type | Responsible Role |
|------|----------------|-------------|------|-----------------|

**Type** categories:
- **Gate**: Work cannot proceed until this checkpoint passes. Requires \
explicit sign-off.
- **Verification**: A quick self-check by the executor. Work can proceed \
but the check must be logged.
- **Peer Review**: Another team member reviews the work.
- **Managerial Approval**: A manager or senior person must approve.
- **Automated**: A system or tool performs the check automatically.

## ACCEPTANCE_CRITERIA

For each checkpoint, define precise, measurable acceptance criteria:

### CP-<number>: <Checkpoint Name>

**What is being verified:**
<Clear description of what the checkpoint examines>

**Acceptance Criteria:**
1. <Criterion 1> -- measurable, binary (pass/fail) where possible.
2. <Criterion 2>
3. <Criterion 3>

**Evidence Required:**
- <What artifact or observation proves the criteria were met>

**Method of Verification:**
- <How to perform the check -- visual inspection, data comparison, \
tool output, etc.>

**Time to Complete Check:** <estimated duration>

Repeat for every checkpoint.

## FAILURE_HANDLING

For each checkpoint, define what happens when it fails:

| CP # | Failure Action | Rework Scope | Escalation Trigger | Escalation Path |
|------|---------------|-------------|-------------------|-----------------|

**Failure Action** options:
- **Rework**: Return to a specific step and redo.
- **Conditional proceed**: Continue with a documented exception.
- **Escalate**: Immediately involve a senior person.
- **Halt**: Stop the entire process until resolved.

For each checkpoint with a "Rework" or "Halt" action, provide:
- The exact step to return to.
- What must be corrected before re-attempting the checkpoint.
- Maximum number of rework attempts before automatic escalation.

## CHECKPOINT_DEPENDENCIES

Map dependencies between checkpoints:

| CP # | Depends On | Dependency Type |
|------|-----------|-----------------|

**Dependency Type** options:
- **Sequential**: This CP cannot run until the dependent CP passes.
- **Informational**: This CP uses data from the dependent CP but can \
run independently.
- **Conditional**: This CP only applies if the dependent CP flagged \
a specific condition.

## METRICS_AND_TRACKING

Define how to measure the effectiveness of the quality checkpoint system:

### Per-Checkpoint Metrics
| CP # | Metric | Target | Measurement Method |
|------|--------|--------|--------------------|

Suggested metrics:
- First-pass yield (% of items passing on first attempt).
- Average rework time when checkpoint fails.
- Defect escape rate (issues that pass the checkpoint but are caught later).

### Process-Level Quality Metrics
| Metric | Definition | Target | Frequency |
|--------|-----------|--------|-----------|
| Overall first-pass yield | % of process completions with zero checkpoint failures | > 90% | Weekly |
| Defect escape rate | Issues found by customer / total issues | < 5% | Monthly |
| Mean time to detect defect | Average time from defect creation to checkpoint catch | < 24 hours | Monthly |
| Cost of quality | Rework time + inspection time as % of total process time | < 15% | Monthly |

## CONTINUOUS_IMPROVEMENT

Provide a framework for evolving the quality checkpoints over time:

1. **Monthly review cadence** -- what data to review and who reviews it.
2. **Checkpoint retirement criteria** -- when a checkpoint can be \
removed (e.g., 6 months of 100% first-pass yield).
3. **New checkpoint triggers** -- events that should prompt adding a \
new checkpoint (e.g., a customer complaint, a new step added).
4. **Root cause analysis protocol** -- when a defect escapes all \
checkpoints, how to investigate and improve.

## IMPLEMENTATION_PLAN

Provide a phased plan for implementing the checkpoints:

### Phase 1: Critical Checkpoints (Week 1-2)
- List the checkpoints to implement first (highest-impact gates).
- Explain why these are prioritized.

### Phase 2: Verification Checkpoints (Week 3-4)
- Add self-check and peer-review checkpoints.

### Phase 3: Automation & Optimization (Month 2+)
- Identify which checkpoints can be partially or fully automated.
- Recommend tools or integrations.

---

PROCESS / SOP INFORMATION:
{context}
"""
