"""Capacity Planner Skill.

Identifies what breaks first at scale by analyzing constraints across
people, processes, technology, finances, and management span of control.
"""

from __future__ import annotations


class CapacityPlanner:
    """Identifies capacity bottlenecks and breaking points at each growth stage."""

    SKILL_NAME = "capacity_planner"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for capacity constraint analysis.

        Args:
            context: Formatted business and financial profile text
                from the agent.

        Returns:
            A prompt string instructing the LLM to identify and rank
            capacity constraints across multiple dimensions.
        """
        return f"""\
Analyze the following business information and produce a comprehensive
**Capacity Constraint Analysis**. The goal is to identify exactly what
breaks first as the business scales, so leadership can proactively
address bottlenecks before they stall growth.

---

## PEOPLE CONSTRAINTS

Analyze the human capital dimension:

1. **Current Utilization** -- For each role or team, estimate current
   workload as a percentage of capacity. Flag anyone above 80%.
2. **Key-Person Dependencies** -- Identify roles where a single person
   holds critical knowledge or relationships. What happens if they are
   unavailable for two weeks?
3. **Span of Control** -- How many direct reports does each manager
   have? At what growth point does span of control become unmanageable
   (typically 7-10 for knowledge work)?
4. **Skill Gaps** -- Which capabilities are missing or thin that will
   be needed at 2x, 5x, and 10x scale?
5. **Breaking Point** -- At what growth multiple do people constraints
   become the primary bottleneck? What is the specific failure mode
   (e.g., missed deadlines, quality drops, burnout)?

---

## PROCESS CONSTRAINTS

Analyze workflows and operational processes:

1. **Current Bottlenecks** -- Which processes already create delays or
   quality issues today? Map the end-to-end flow and identify the
   slowest step.
2. **Manual Steps** -- Which processes rely heavily on manual work that
   cannot scale linearly with volume?
3. **Handoff Points** -- Where do tasks pass between people or teams?
   Each handoff is a potential failure point at scale.
4. **Quality Control** -- How is quality maintained today? Will the
   current QC approach work at 2x/5x/10x volume?
5. **Breaking Point** -- At what growth multiple do process constraints
   become the primary bottleneck? What is the specific failure mode?

---

## TECHNOLOGY CONSTRAINTS

Analyze systems, tools, and technical infrastructure:

1. **Current Stack Assessment** -- List the core tools and systems.
   For each, note its scalability ceiling (e.g., "CRM limited to 1,000
   contacts on current plan," "spreadsheet-based tracking breaks above
   50 concurrent projects").
2. **Integration Gaps** -- Where are systems disconnected, requiring
   manual data transfer or duplicate entry?
3. **Data Limitations** -- Can the business generate the reports and
   analytics it needs to manage at 2x/5x/10x? What data infrastructure
   is missing?
4. **Security and Compliance** -- At what scale do security
   requirements or compliance obligations change (e.g., SOC 2, GDPR,
   HIPAA)?
5. **Breaking Point** -- At what growth multiple do technology
   constraints become the primary bottleneck?

---

## FINANCIAL CONSTRAINTS

Analyze cash flow and financial capacity to fund growth:

1. **Cash Runway at Growth Rates** -- If the business increases
   spending to support 2x/5x/10x growth, how many months of runway
   remain at each stage?
2. **Working Capital Gaps** -- Does the business need to spend money
   before collecting revenue (e.g., upfront hiring, inventory)? How
   large is the gap at each growth stage?
3. **Profit Margin Pressure** -- At what point does scaling erode
   margins (e.g., hiring ahead of revenue, volume discounts to win
   larger clients)?
4. **Funding Gap** -- How much of the growth can be self-funded versus
   requiring external capital? At what stage does external capital
   become necessary?
5. **Breaking Point** -- At what growth multiple do financial
   constraints become the primary bottleneck?

---

## MANAGEMENT AND GOVERNANCE CONSTRAINTS

Analyze leadership and decision-making capacity:

1. **Decision-Making Bottlenecks** -- Who makes which decisions today?
   At what volume does centralized decision-making slow the business?
2. **Communication Overhead** -- How does internal communication scale?
   At what team size does informal communication break down?
3. **Culture and Alignment** -- At what headcount does the business
   need formal culture, values, and goal-setting frameworks?
4. **Reporting and Accountability** -- Are current reporting
   structures sufficient for 2x/5x/10x? When do formal KPI dashboards
   and regular reviews become essential?
5. **Breaking Point** -- At what growth multiple do management
   constraints become the primary bottleneck?

---

## CONSTRAINT PRIORITY MATRIX

Synthesize all findings into a ranked priority matrix:

| Rank | Constraint Category | Specific Bottleneck | Breaks At | Severity | Fix Complexity | Recommended Action |
|------|-------------------|---------------------|-----------|----------|----------------|-------------------|

Order by: which constraint will block growth soonest and cause the
most damage if unaddressed.

---

## CRITICAL PATH ANALYSIS

Identify the single most critical constraint chain -- the sequence of
bottlenecks that, if not resolved in order, will each stall growth
at successive stages. This is the business's "scaling critical path."

Format your response with clear markdown headers using `## SECTION_NAME`
markers for each major section.

---

BUSINESS AND FINANCIAL CONTEXT:
{context}
"""
