"""Automation Assessor Skill.

Audits current workflows and processes for automation potential,
providing ROI estimates, implementation priority, and recommended
tools for each automation opportunity.
"""

from __future__ import annotations


class AutomationAssessor:
    """Audits workflows for automation opportunities with ROI estimates."""

    SKILL_NAME = "automation_assessor"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for automation opportunity assessment.

        Args:
            context: Formatted business and financial profile text
                from the agent.

        Returns:
            A prompt string instructing the LLM to identify, evaluate,
            and prioritize automation opportunities with ROI analysis.
        """
        return f"""\
Analyze the following business information and produce a comprehensive
**Automation Opportunity Assessment**. Identify every workflow or process
that can be partially or fully automated, estimate the ROI, and
prioritize implementation.

---

## CURRENT WORKFLOW AUDIT

For each major business process or workflow identified (or reasonably
inferred), provide:

1. **Process Name** -- Clear label for the workflow.
2. **Current State** -- How is it done today? Manual, semi-automated,
   or fully automated?
3. **Frequency** -- How often is this process performed (daily, weekly,
   per-client, per-project)?
4. **Current Time Investment** -- Estimated hours per week or month
   spent on this process across all staff involved.
5. **Current Cost** -- Estimated dollar cost based on time investment
   and loaded labor rates.
6. **Error Rate / Quality Issues** -- Does the manual process introduce
   errors, inconsistencies, or delays?
7. **Scalability Assessment** -- Can this process handle 2x, 5x, 10x
   volume in its current form? At what point does it break?

---

## AUTOMATION OPPORTUNITIES

For each process identified as an automation candidate, provide:

1. **Process to Automate** -- Reference from the audit above.
2. **Automation Approach** -- Describe the recommended automation
   method (e.g., workflow automation tool, custom integration, AI/ML,
   RPA, template system, self-service portal).
3. **Recommended Tools** -- Specific tools or platforms to implement
   the automation (e.g., Zapier, Make, n8n, custom API integrations,
   specific SaaS products). Include free/paid tiers where relevant.
4. **Implementation Complexity** -- Simple (days), Moderate (weeks),
   or Complex (months). Explain what makes it that level.
5. **Implementation Cost** -- One-time setup cost (internal time plus
   any tool/vendor costs) and ongoing monthly cost.
6. **Time Savings** -- Hours per week or month recovered after
   automation is in place.
7. **Dollar Savings** -- Annual cost savings from reduced labor,
   fewer errors, and faster throughput.
8. **ROI Calculation** -- Provide a clear ROI formula:
   `ROI = (Annual Savings - Annual Cost) / Implementation Cost`
   Show the numbers and the resulting ROI percentage and payback
   period in months.
9. **Scaling Impact** -- How does this automation specifically
   remove or reduce a scaling bottleneck?
10. **Risk / Considerations** -- Any risks, dependencies, or
    change-management considerations.

---

## AUTOMATION PRIORITY MATRIX

Rank all opportunities in a priority matrix:

| Priority | Process | ROI | Payback Period | Implementation Effort | Scaling Impact |
|----------|---------|-----|----------------|----------------------|----------------|

Order by: highest ROI and shortest payback period first, weighted by
scaling impact.

---

## QUICK WINS

Highlight the top 3-5 automations that can be implemented within
30 days with minimal cost and immediate impact. For each, provide
a brief implementation plan (3-5 steps).

---

## AUTOMATION ROADMAP

Lay out a phased automation implementation plan:
- **Phase 1 (0-30 days):** Quick wins
- **Phase 2 (30-90 days):** Medium-complexity, high-ROI automations
- **Phase 3 (90-180 days):** Complex integrations and system overhauls

For each phase, estimate the cumulative hours saved per month and
cumulative dollar savings.

---

## TOTAL AUTOMATION IMPACT SUMMARY

Summarize the aggregate impact if all recommended automations are
implemented:
- Total hours saved per month
- Total annual dollar savings
- Total implementation investment
- Overall ROI and payback period
- Net capacity unlocked (equivalent FTEs freed up)

Format your response with clear markdown headers using `## SECTION_NAME`
markers for each major section.

---

BUSINESS AND FINANCIAL CONTEXT:
{context}
"""
