"""Delegation Analyzer Skill.

Examines what the owner(s) and founder(s) are personally handling that could
and should be delegated, then builds a phased delegation roadmap with
specific hand-off targets.
"""

from __future__ import annotations


class DelegationAnalyzer:
    """Analyzes founder/owner task load and produces a delegation roadmap."""

    SKILL_NAME = "delegation_analyzer"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for delegation analysis.

        Args:
            context: Formatted business and team profile text from the agent.

        Returns:
            A prompt string instructing the LLM to produce a structured
            delegation analysis and roadmap.
        """
        return f"""\
Analyze the owner's/founder's current task load for the business described
below and produce a comprehensive delegation plan.

## DELEGATION_ANALYSIS

Deliver the following sub-sections:

### 1. Owner Task Inventory
List every task or responsibility the owner/founder is currently performing
(or likely performing based on context). Categorize each as:
- **Strategic**: vision, long-term planning, high-stakes partnerships.
- **Managerial**: team oversight, performance reviews, hiring decisions.
- **Operational**: day-to-day execution, client delivery, admin.
- **Technical**: hands-on production, coding, design, etc.
- **Sales / BD**: prospecting, proposals, closing deals.
- **Administrative**: scheduling, invoicing, bookkeeping, email management.

### 2. Delegation Suitability Matrix
For each task, assess:
| Task | Category | Current Time Spent (est. hrs/wk) | Delegation Suitability (high / medium / low) | Reason |

Tasks with **low** suitability are those only the owner can do (e.g., vision
setting, key relationship management). Everything else should be evaluated
for delegation.

### 3. Delegation Priority Tiers
Group delegable tasks into:
- **Immediate (0-30 days)**: tasks that can be handed off now with minimal
  training. These free up the most owner time with the least effort.
- **Short-term (1-3 months)**: tasks that need some process documentation
  or light training before hand-off.
- **Long-term (3-6 months)**: tasks that require hiring, significant
  training, or process redesign.

### 4. Delegation Targets
For each delegable task, identify:
- Who on the current team could absorb it (name and role if known).
- If no current team member is suitable, specify the role to hire or
  outsource.
- What training, documentation, or tooling is needed for a clean hand-off.

### 5. Delegation Roadmap
Provide a phased timeline:
- **Phase 1 (Weeks 1-4)**: specific tasks to delegate, to whom, with
  hand-off steps.
- **Phase 2 (Months 2-3)**: next wave of delegation with any prerequisites.
- **Phase 3 (Months 4-6)**: final transitions, including any new hires.

For each phase, estimate the hours per week freed for the owner.

### 6. Owner's Ideal Time Allocation
Propose a target time-allocation breakdown for the owner post-delegation:
- Strategic work: ___%
- Business development: ___%
- Team leadership: ___%
- Operational (residual): ___%

Justify the allocation based on the business's current stage and goals.

### 7. Delegation Risk Mitigation
- Identify risks of each delegation (quality drop, client relationship
  disruption, knowledge loss).
- Recommend safeguards: check-in cadences, escalation protocols, quality
  gates.

Use specific names, roles, and details from the context. State assumptions
where data is incomplete.

---

BUSINESS CONTEXT:
{context}
"""
