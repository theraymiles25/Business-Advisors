"""Training Roadmap Builder Skill.

Creates a prioritized learning and development plan for each role or
individual, tying every training initiative to a measurable business
outcome or KPI.
"""

from __future__ import annotations


class TrainingRoadmapBuilder:
    """Builds per-role training plans tied to business outcomes."""

    SKILL_NAME = "training_roadmap_builder"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for training-roadmap creation.

        Args:
            context: Formatted business and team profile text from the agent.

        Returns:
            A prompt string instructing the LLM to produce a structured
            training roadmap.
        """
        return f"""\
Build a comprehensive training and development roadmap for the business
described below.

## TRAINING_ROADMAP

Deliver the following sub-sections:

### 1. Development Needs Matrix
For each role or known team member, identify the top 1-3 development
priorities:
| Person / Role | Development Need | Current Level | Target Level | Business Outcome Tied To |

Levels: novice / basic / proficient / advanced / expert.

### 2. Training Plan by Priority
Organize training initiatives into priority tiers:

**Tier 1 -- Critical (0-3 months)**
Initiatives that address urgent skill gaps blocking current business
performance.

**Tier 2 -- High (3-6 months)**
Initiatives that support near-term growth goals or reduce key-person risk.

**Tier 3 -- Strategic (6-12 months)**
Initiatives that build future capabilities aligned with the 12-24 month
roadmap.

For each initiative, specify:
- **Participant(s)**: who should attend / complete.
- **Format**: online course, in-person workshop, certification program,
  mentorship, on-the-job project, peer learning, coaching, etc.
- **Specific Resource** (if applicable): name a well-known course,
  certification, or platform (e.g., "Google Project Management Certificate
  on Coursera", "HubSpot Inbound Marketing Certification").
- **Duration**: estimated hours or weeks to complete.
- **Cost Estimate**: per-person cost range (free / $100-500 / $500-2K /
  $2K-5K / $5K+).
- **Business KPI Impact**: which metric improves and by how much
  (estimate).

### 3. Cross-Training Plan
- Identify the top 3-5 knowledge silos (skills held by only one person).
- For each, recommend a cross-training approach: shadowing, documentation,
  pair work, or formal training.
- Set a target date for achieving backup coverage.

### 4. Leadership Development
- Identify team members with leadership potential.
- Recommend a leadership development path for each:
  - Stretch assignments.
  - Management training.
  - Mentorship pairings.
  - Gradual responsibility expansion.

### 5. Learning Culture Recommendations
Recommend 3-5 practices to build a continuous-learning culture:
- Learning budget per employee.
- Dedicated learning time (e.g., "Learning Fridays").
- Knowledge-sharing sessions.
- Internal mentorship program.
- Conference or community participation.

### 6. Budget and Timeline Summary
Provide a consolidated view:
| Quarter | Initiatives | Participants | Est. Total Cost | Expected Outcome |

Include total annual training investment as a dollar amount and as a
percentage of payroll.

### 7. Measurement Framework
Define how to measure training ROI:
- Pre/post skill assessments.
- Performance metric changes.
- Employee engagement or satisfaction shifts.
- Retention impact.
- Time-to-competency tracking.

Use specific names, roles, and business goals from the context. State
assumptions where data is incomplete.

---

BUSINESS CONTEXT:
{context}
"""
