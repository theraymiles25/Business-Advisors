"""Process Decomposer Skill.

Takes a service, task, or operational process and recursively decomposes it
into a hierarchy of tasks, subtasks, and atomic actions. The output is a
structured breakdown that serves as the raw material for SOP generation.
"""

from __future__ import annotations


class ProcessDecomposer:
    """Recursively decomposes a process into tasks, subtasks, and actions."""

    SKILL_NAME = "process_decomposer"

    def get_prompt(self, context: str) -> str:
        """Return a prompt that decomposes a process into granular steps.

        Args:
            context: A description of the service, task, or process to
                decompose, along with any relevant business context
                (team size, tools used, customer expectations, etc.).

        Returns:
            A prompt string instructing the LLM to produce a hierarchical
            process decomposition.
        """
        return f"""\
You are a process decomposition specialist. Your job is to take the \
service or task described below and recursively break it into a \
complete hierarchy of steps that could be followed by any competent \
team member.

Produce the decomposition using this hierarchy:

**Level 1 -- Process**: The overall service or task being decomposed.
**Level 2 -- Phases**: Major stages of the process (typically 3-7).
**Level 3 -- Tasks**: Discrete units of work within each phase.
**Level 4 -- Subtasks**: Smaller steps that make up each task.
**Level 5 -- Actions**: Atomic, observable actions a person performs \
(e.g., "Open the client intake form in the CRM," "Verify the email \
address matches the signed contract").

## DECOMPOSITION_RULES

Follow these rules strictly:

1. **Completeness** -- Every step required to go from start to finish \
must appear. Do not skip "obvious" steps; what is obvious to an expert \
is not obvious to a new hire.
2. **Atomicity at Level 5** -- An action should be a single, verifiable \
act. If you can break it further, do so.
3. **Sequencing** -- Number each item to preserve execution order. \
Where steps can happen in parallel, note them explicitly.
4. **Inputs & Outputs** -- For each task (Level 3), state what inputs \
are required and what outputs are produced.
5. **Decision Points** -- Mark any step that requires a decision with \
a [DECISION] tag and list the possible branches.
6. **Handoff Points** -- Mark steps where responsibility passes to a \
different role with a [HANDOFF] tag.
7. **Tools & Systems** -- Note any software, template, or physical tool \
used at each action.
8. **Time Estimates** -- Provide a rough time estimate for each task \
(Level 3).
9. **Error Risks** -- For any step where errors are common, add a \
[RISK] tag with a brief description of the typical failure mode.

## OUTPUT_FORMAT

Use this markdown structure:

```
# Process: <Process Name>

## Phase 1: <Phase Name>

### 1.1 Task: <Task Name>
- **Input:** <what is needed>
- **Output:** <what is produced>
- **Time Estimate:** <duration>
- **Owner Role:** <role>

#### 1.1.1 Subtask: <Subtask Name>
  - 1.1.1.1 Action: <Atomic action description> [TOOL: <tool>]
  - 1.1.1.2 Action: <Atomic action description>
  - 1.1.1.3 Action: <Description> [DECISION] -> Branch A / Branch B
  - 1.1.1.4 Action: <Description> [HANDOFF -> <Role>]
  - 1.1.1.5 Action: <Description> [RISK: <failure mode>]
```

Repeat for all phases, tasks, subtasks, and actions.

After the full decomposition, add a brief:

## DECOMPOSITION_SUMMARY
- Total phases
- Total tasks
- Total subtasks
- Total actions
- Key decision points count
- Key handoff points count
- Highest-risk steps (list the top 3)

---

PROCESS / SERVICE TO DECOMPOSE:
{context}
"""
