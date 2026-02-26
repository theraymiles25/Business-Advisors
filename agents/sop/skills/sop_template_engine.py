"""SOP Template Engine Skill.

Takes a decomposed process (output from ProcessDecomposer or equivalent
context) and formats it into a standardized SOP document with all required
sections: Purpose, Scope, Definitions, Responsibilities, Procedure Steps,
Exceptions & Edge Cases, Related Documents, and Revision History.
"""

from __future__ import annotations


class SOPTemplateEngine:
    """Formats decomposed process steps into a standardized SOP document."""

    SKILL_NAME = "sop_template_engine"

    def get_prompt(self, context: str) -> str:
        """Return a prompt that produces a complete, formatted SOP document.

        Args:
            context: A process decomposition, business context, and any
                additional notes about the process. Ideally includes the
                output from ProcessDecomposer plus relevant business
                profile information.

        Returns:
            A prompt string instructing the LLM to produce a fully
            formatted SOP document.
        """
        return f"""\
You are a technical writer specializing in operational documentation. \
Using the process information provided below, produce a complete, \
professional Standard Operating Procedure (SOP) document.

The SOP must follow this exact structure:

## SOP_HEADER

- **SOP Number:** [Assign a logical number, e.g., SOP-OPS-001]
- **Title:** [Clear, descriptive title]
- **Version:** 1.0
- **Effective Date:** [TBD]
- **Review Date:** [Effective Date + 90 days]
- **Department:** [Infer from context]
- **Classification:** [Internal / Confidential / Public]

## SOP_PURPOSE

Write 2-4 sentences explaining **why** this SOP exists. Focus on the \
business outcome it protects or enables. Reference the financial impact \
of inconsistent execution if applicable.

## SOP_SCOPE

Define:
- **In Scope:** What processes, roles, and situations this SOP covers.
- **Out of Scope:** What is explicitly excluded (to prevent confusion).
- **Applicability:** Which teams, departments, or roles must follow it.

## SOP_DEFINITIONS

List every specialized term, acronym, or internal jargon used in the \
procedure. Provide a clear, one-sentence definition for each. Include \
at least 5 terms even if you need to define seemingly obvious ones -- \
new hires will thank you.

## SOP_RESPONSIBILITIES

Use a RACI-style table:

| Role | Responsibility | RACI Level |
|------|---------------|------------|
| ...  | ...           | R/A/C/I    |

Clearly distinguish between who **does** the work (R), who **approves** \
(A), who is **consulted** (C), and who is **informed** (I).

## SOP_PROCEDURE

Write the procedure as numbered steps with sub-steps. Follow these rules:

1. Each step starts with an **action verb** (e.g., "Open," "Verify," \
"Send," "Record," "Escalate").
2. Include the **tool or system** used in brackets, e.g., [CRM], \
[Email], [Spreadsheet].
3. Where a decision is needed, use an **IF/THEN** structure:
   - IF <condition>, THEN <action>.
   - ELSE <alternative action>.
4. Mark quality checkpoints with a **[QC]** tag.
5. Mark handoff points with a **[HANDOFF]** tag and specify the \
receiving role.
6. Include expected **time** for steps that have meaningful duration.
7. Be specific enough that a person with no prior experience in this \
process could execute each step correctly.

## SOP_EXCEPTIONS

List all known exceptions, edge cases, and non-standard scenarios. For \
each, provide:
- **Trigger condition** -- what makes this an exception.
- **Handling procedure** -- step-by-step instructions.
- **Escalation path** -- who to contact if the exception handler is \
unsure.

Include at least 3 exceptions even if you need to anticipate likely ones.

## SOP_RELATED_DOCUMENTS

List references to:
- Other SOPs that connect to this one (upstream or downstream).
- Templates, forms, or checklists used in the procedure.
- External references (regulations, vendor documentation, etc.).

Use this format:
| Document | Type | Location |
|----------|------|----------|
| ...      | ...  | ...      |

## SOP_REVISION_HISTORY

Provide a placeholder revision history table:

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0     | TBD  | TBD    | Initial release |

## SOP_APPROVAL

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Author | TBD | _________ | _____ |
| Reviewer | TBD | _________ | _____ |
| Approver | TBD | _________ | _____ |

---

PROCESS INFORMATION AND CONTEXT:
{context}
"""
