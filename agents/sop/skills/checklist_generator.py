"""Checklist Generator Skill.

Converts a completed SOP document into actionable, daily-use checklists
that team members can print or load into task management tools. Produces
multiple checklist variants optimized for different use cases.
"""

from __future__ import annotations


class ChecklistGenerator:
    """Converts SOPs into actionable checklists for daily operations."""

    SKILL_NAME = "checklist_generator"

    def get_prompt(self, context: str) -> str:
        """Return a prompt that converts an SOP into practical checklists.

        Args:
            context: A completed SOP document or process description,
                along with any relevant business context (team structure,
                tools in use, frequency of execution, etc.).

        Returns:
            A prompt string instructing the LLM to produce multiple
            checklist formats derived from the SOP.
        """
        return f"""\
You are an operations efficiency specialist who converts formal SOPs into \
practical, daily-use checklists. Given the SOP or process information \
below, produce the following checklist variants.

## EXECUTION_CHECKLIST

A step-by-step checklist that a team member follows **each time** they \
execute this process. Requirements:

1. Each item is a single, actionable step starting with a verb.
2. Group items by phase or stage with clear headers.
3. Include checkbox placeholders: `[ ]` before each item.
4. Add blank fields for variable data the executor must fill in:
   - `____` for text entries (e.g., client name, date).
   - `[Y/N]` for yes/no verifications.
5. Mark mandatory quality checkpoints with **[QC REQUIRED]**.
6. Mark handoff points with **[HANDOFF TO: <Role>]**.
7. Include a header block for metadata:
   - Process Name
   - Date of Execution
   - Executed By
   - Client / Project Reference
   - Start Time / End Time
8. Include a sign-off section at the end for the executor and reviewer.

## QUALITY_CHECKLIST

A focused checklist for the **reviewer or quality assurance person** who \
verifies the process was completed correctly. Requirements:

1. List only the verification and quality checkpoint items.
2. For each item, state:
   - What to check.
   - Acceptance criteria (measurable and specific).
   - `[PASS/FAIL]` indicator.
3. Include space for reviewer notes on each item.
4. Add a final disposition field: **Approved / Requires Rework / Escalated**.

## QUICK_REFERENCE_CARD

A condensed, one-page (roughly 15-25 items) reference card for \
experienced team members who know the process but need a memory aid. \
Requirements:

1. Abbreviate steps to their essence (3-8 words each).
2. Highlight only the most critical steps and common gotchas.
3. Include key decision points with brief branch descriptions.
4. List emergency contacts or escalation paths.
5. Fit on a single printed page.

## SUPERVISOR_CHECKLIST

A checklist for the **manager or supervisor** overseeing this process. \
Requirements:

1. Focus on oversight, not execution.
2. Include items like:
   - Confirm the executor has the required prerequisites.
   - Verify the process was completed by the deadline.
   - Review the quality checklist results.
   - Sign off on completion.
   - Log any exceptions or deviations.
3. Include a brief exceptions log table:
   | Date | Exception | Resolution | Escalated? |
   |------|-----------|------------|------------|

## ONBOARDING_CHECKLIST

A training-oriented checklist for **new hires** learning this process \
for the first time. Requirements:

1. Include learning objectives at the top.
2. Break execution into stages with "observe," "assist," and "solo" \
progression markers:
   - **[OBSERVE]** -- watch an experienced person do this step.
   - **[ASSIST]** -- do this step with supervision.
   - **[SOLO]** -- do this step independently.
3. Include knowledge check questions after key stages.
4. Add space for the trainer's initials and date at each milestone.
5. Include a competency sign-off section at the end.

---

For each checklist, use clear markdown formatting with headers and \
checkboxes. Make them ready to copy into a task management tool or \
print directly.

---

SOP / PROCESS INFORMATION:
{context}
"""
