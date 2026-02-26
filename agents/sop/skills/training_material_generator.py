"""Training Material Generator Skill.

Converts finalized SOPs into structured onboarding and training documents.
Produces learning objectives, curriculum outlines, assessment criteria,
and progressive skill-building plans.
"""

from __future__ import annotations


class TrainingMaterialGenerator:
    """Converts SOPs into onboarding and training documentation."""

    SKILL_NAME = "training_material_generator"

    def get_prompt(self, context: str) -> str:
        """Return a prompt that generates training materials from an SOP.

        Args:
            context: A completed SOP document or process description,
                along with any relevant information about the team,
                current training practices, and new-hire experience
                levels.

        Returns:
            A prompt string instructing the LLM to produce comprehensive
            training materials derived from the SOP.
        """
        return f"""\
You are a corporate training specialist and instructional designer. \
Given the SOP or process information below, produce comprehensive \
training materials that can be used for onboarding new hires and \
upskilling existing team members.

## LEARNING_OBJECTIVES

Define clear, measurable learning objectives using Bloom's Taxonomy \
action verbs. Structure them in three tiers:

**Foundational (Know)**
- List 3-5 objectives focused on knowledge and comprehension.
- Example: "Identify the five phases of the client onboarding process."

**Applied (Do)**
- List 3-5 objectives focused on application and execution.
- Example: "Execute the intake form completion process with zero errors."

**Mastery (Optimize)**
- List 2-3 objectives focused on analysis, evaluation, and improvement.
- Example: "Evaluate the current process for bottlenecks and propose \
improvements."

## PREREQUISITES

List everything a trainee must know or have access to **before** \
starting this training:

| Prerequisite | Type | How to Verify |
|-------------|------|---------------|
| ...         | Knowledge / Skill / Access / Tool | ... |

## CURRICULUM_OUTLINE

Design a structured curriculum with modules and estimated durations:

### Module 1: <Title>
- **Duration:** <time>
- **Format:** Classroom / Self-paced / Shadowing / Hands-on / Video
- **Topics covered:**
  - Topic A
  - Topic B
- **Activities:**
  - Activity 1 (description, duration)
  - Activity 2 (description, duration)
- **Key takeaways:**
  - Takeaway 1
  - Takeaway 2

Repeat for each module. A typical process should have 3-6 modules.

## PROGRESSIVE_SKILL_BUILDING

Map the training journey from observation to independence:

| Week | Focus Area | Method | Trainee Role | Supervisor Role | Milestone |
|------|-----------|--------|-------------|-----------------|-----------|
| 1    | ...       | ...    | Observer    | Demonstrator    | ...       |
| 2    | ...       | ...    | Assisted    | Coach           | ...       |
| 3    | ...       | ...    | Independent | Reviewer        | ...       |

Include specific criteria for advancing from one stage to the next.

## REFERENCE_MATERIALS

List all materials the trainee should have access to during and after \
training:

| Material | Format | Location | When to Use |
|----------|--------|----------|-------------|
| SOP document | PDF / Wiki | ... | During and after training |
| Checklist | Printable / App | ... | During every execution |
| Quick reference card | Laminated card / PDF | ... | After training |
| Video walkthrough | Video | ... | During self-paced modules |

## ASSESSMENT_PLAN

Design assessments for each tier of learning objectives:

### Knowledge Assessment
- Format: Written quiz / Multiple choice
- Passing score: 80%
- Provide 5-10 sample questions with answer key.

### Practical Assessment
- Format: Observed task completion
- Criteria:
  | Step | Criteria | Pass / Fail |
  |------|----------|-------------|
  | ...  | ...      | ...         |
- The trainee must complete the full process with zero critical errors \
and no more than 2 minor errors.

### Competency Certification
- Format: Independent execution + supervisor sign-off
- Requirements:
  - Complete 3 independent executions with passing quality scores.
  - Score 80%+ on the knowledge assessment.
  - Receive supervisor sign-off.

## REFRESHER_SCHEDULE

Define when and how to deliver refresher training:

| Trigger | Format | Duration | Content Focus |
|---------|--------|----------|---------------|
| Quarterly (routine) | Self-paced review | 30 min | Full SOP review + quiz |
| After process change | Instructor-led | 1 hour | Changed steps only |
| After error incident | 1-on-1 coaching | 30 min | Error root cause + correct procedure |
| Annual recertification | Full assessment | 2 hours | Complete knowledge + practical test |

## TRAINER_GUIDE

Provide guidance for the person delivering the training:

1. **Preparation checklist** -- what to set up before the session.
2. **Teaching tips** -- specific advice for difficult or error-prone steps.
3. **Common trainee mistakes** -- what to watch for and how to correct.
4. **Frequently asked questions** -- anticipated questions with answers.
5. **Feedback protocol** -- how and when to give constructive feedback.

---

SOP / PROCESS INFORMATION AND TEAM CONTEXT:
{context}
"""
