"""Skills Gap Analyzer Skill.

Compares the team's current capabilities against present and future
business needs, then recommends whether to hire, train, or outsource
for each identified gap.
"""

from __future__ import annotations


class SkillsGapAnalyzer:
    """Identifies and prioritizes skills gaps relative to business requirements."""

    SKILL_NAME = "skills_gap_analyzer"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for skills-gap analysis.

        Args:
            context: Formatted business and team profile text from the agent.

        Returns:
            A prompt string instructing the LLM to produce a structured
            skills-gap assessment.
        """
        return f"""\
Perform a skills-gap analysis for the business described below by comparing
the team's current capabilities against what the business needs now and
over the next 12-24 months.

## SKILLS_GAP_ASSESSMENT

Deliver the following sub-sections:

### 1. Required Skills Inventory
List every critical skill category the business needs, organized by domain:
- **Technical / Functional**: e.g., software development, data analysis,
  design, accounting, legal, etc.
- **Leadership / Management**: e.g., people management, project management,
  strategic planning.
- **Sales & Marketing**: e.g., content creation, paid acquisition, CRM
  management, business development.
- **Operations**: e.g., process design, quality assurance, supply chain,
  customer support.
- **Emerging / Future**: skills the business will need in 12-24 months
  based on its growth trajectory and strategic goals.

### 2. Current Capability Map
For each required skill, indicate:
| Skill | Current Coverage (who) | Proficiency Level (expert / proficient / basic / none) | Dependency Risk (single person vs. shared) |

### 3. Gap Identification
For each gap, provide:
| Skill Gap | Severity (critical / high / medium / low) | Business Impact | Current Workaround (if any) |

Rank gaps by severity, with critical gaps first.

### 4. Remediation Strategy
For each gap, recommend the best approach:
- **Hire**: full-time or part-time -- include suggested role title and
  seniority level.
- **Train**: which existing team member(s), what training, estimated time
  to competency.
- **Outsource**: to what type of provider (agency, freelancer, consultant),
  estimated cost range, and timeline.
- **Automate**: if a tool or system could fill the gap, name specific
  options.

Include a prioritized action sequence -- what to address first, second, etc.

### 5. Future-Proofing Recommendations
- Identify 2-3 skill areas the business should start building now to stay
  ahead of industry trends or support its 12-24 month roadmap.
- Recommend how to build these capabilities incrementally.

Use specific names, roles, and business details from the context. Where
data is incomplete, state assumptions and flag what information would
sharpen the analysis.

---

BUSINESS CONTEXT:
{context}
"""
