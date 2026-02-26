"""Milestone Trigger Mapper Skill.

Creates a revenue-triggered scaling roadmap that maps specific business
milestones to concrete actions: "At $500K, hire ops manager. At $1M,
implement ERP." Each milestone includes the investments, hires,
infrastructure changes, and process improvements to execute.
"""

from __future__ import annotations


class MilestoneTriggerMapper:
    """Maps revenue-triggered milestones to concrete scaling actions."""

    SKILL_NAME = "milestone_trigger_mapper"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for milestone-triggered roadmapping.

        Args:
            context: Formatted business and financial profile text
                from the agent.

        Returns:
            A prompt string instructing the LLM to produce a
            milestone-triggered scaling roadmap with concrete actions
            at each revenue stage.
        """
        return f"""\
Analyze the following business and financial data to produce a
**Milestone-Triggered Scaling Roadmap**. This roadmap tells the
business owner exactly what to do at each revenue milestone to
prepare for the next stage of growth.

---

## CURRENT STATE BASELINE

Establish the starting point:
- Current annual revenue (or best estimate)
- Current monthly revenue run rate
- Current headcount
- Current infrastructure and tool stack (summarize)
- Current operational capacity (how much more volume can be handled
  without changes?)
- Available budget for growth investments

---

## MILESTONE MAP

Define 6-10 revenue milestones appropriate for this business, starting
from the current revenue and progressing through 10x growth. For a
business at $200K ARR, milestones might be: $300K, $500K, $750K, $1M,
$1.5M, $2M, $3M, $5M. Adjust the milestones based on the actual
starting point.

For EACH milestone, provide:

### Milestone: $[AMOUNT] ARR

1. **Revenue Trigger** -- The specific ARR (or MRR) that activates
   this milestone's actions.
2. **What Changes at This Stage** -- Brief description of what is
   different about the business at this revenue level versus the
   previous milestone (e.g., client volume, team size, complexity).
3. **Key Hires** -- Specific roles to recruit at this milestone.
   Include:
   - Role title
   - Full-time / Part-time / Contractor / Fractional
   - Expected total cost (salary + benefits)
   - Primary responsibility and the bottleneck it relieves
4. **Infrastructure Changes** -- Tools, systems, or platforms to
   add, upgrade, or replace. Include:
   - Specific product recommendation
   - Monthly/annual cost
   - What it replaces or augments
5. **Process Improvements** -- Workflows to formalize, automate,
   or restructure. Include:
   - The process
   - Current state (manual, ad-hoc, etc.)
   - Target state (automated, documented, delegated)
   - Estimated implementation effort
6. **Automation Deployments** -- Specific automations to implement
   at this stage, with expected time and cost savings.
7. **Investment Required** -- Total capital needed to execute all
   actions at this milestone, broken down by:
   - Hiring costs (annualized)
   - Technology costs (annualized)
   - One-time implementation costs
   - Total incremental annual cost
8. **Affordability Assessment** -- Can the business fund these
   investments from operating cash flow at this revenue level?
   If not, what is the funding gap? Consider the expected profit
   margin at this revenue level.
9. **Risk If Delayed** -- What happens if the business reaches this
   revenue level but does NOT make these investments? Describe the
   specific operational, quality, or growth consequences.
10. **Leading Indicators** -- Metrics to watch that signal this
    milestone is approaching (e.g., "pipeline value exceeds $150K,"
    "team utilization above 85% for 3 consecutive months").

---

## MILESTONE SUMMARY TABLE

| Milestone | Key Hires | Major Infrastructure | Total Annual Investment | Self-Fundable? | Timeline Estimate |
|-----------|-----------|---------------------|----------------------|----------------|------------------|

---

## CRITICAL DEPENDENCIES

Identify actions that MUST happen at earlier milestones to enable
later ones. For example, implementing a CRM at $500K enables the
sales automation needed at $1M. Draw out the dependency chain.

---

## MILESTONE DASHBOARD

Recommend 5-8 KPIs that the business should track on a monthly basis
to know which milestone they are approaching and whether they are
ready. For each KPI:
- Name
- Current value
- Trigger thresholds for each milestone
- Data source / how to measure

Format your response with clear markdown headers using `## SECTION_NAME`
markers for each major section.

---

BUSINESS AND FINANCIAL CONTEXT:
{context}
"""
