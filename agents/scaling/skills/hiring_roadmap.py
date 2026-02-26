"""Hiring Roadmap Skill.

Sequences the roles a business needs to hire and when, based on
growth triggers such as revenue milestones, customer volume
thresholds, and workload capacity indicators.
"""

from __future__ import annotations


class HiringRoadmap:
    """Sequences roles to hire and when, tied to growth triggers."""

    SKILL_NAME = "hiring_roadmap"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for growth-triggered hiring sequencing.

        Args:
            context: Formatted business and financial profile text
                from the agent.

        Returns:
            A prompt string instructing the LLM to produce a sequenced
            hiring plan tied to specific business growth triggers.
        """
        return f"""\
Analyze the following business information and produce a comprehensive
**Hiring Roadmap** that sequences every role the business should hire
as it scales, tied to specific growth triggers.

---

## CURRENT TEAM ASSESSMENT

1. **Current Roster** -- List every known role or team member with
   their primary function. If specific names are not available, list
   functional roles (e.g., "Owner/CEO," "Senior Developer," "VA").
2. **Capacity Utilization** -- For each role, estimate current
   utilization as a percentage. Identify anyone above 85% (at risk
   of burnout or becoming a bottleneck).
3. **Coverage Gaps** -- Functions currently handled by the wrong
   person (e.g., CEO doing bookkeeping) or not handled at all.
4. **Key-Person Risk** -- Roles where a single person holds critical
   institutional knowledge, client relationships, or technical
   expertise with no backup.

---

## HIRING SEQUENCE

For each recommended hire, provide the following in the order they
should be made:

### Hire #N: [Role Title]

1. **Role Title** -- The job title.
2. **Hiring Trigger** -- The specific, measurable event that signals
   it is time to hire this role. Use concrete triggers such as:
   - Revenue milestone (e.g., "When ARR exceeds $500K")
   - Customer volume (e.g., "When active clients exceed 30")
   - Workload indicator (e.g., "When project backlog exceeds 6 weeks")
   - Team capacity (e.g., "When average utilization exceeds 90%")
   - Pain indicator (e.g., "When client complaints about response time
     exceed 3 per month")
3. **Employment Type** -- Full-time, Part-time, Contractor, Fractional,
   or Agency. Justify the choice.
4. **Expected Salary Range** -- Annual compensation range based on
   industry and market benchmarks. Include total cost of employment
   (salary + benefits + taxes, approximately 1.25-1.4x base).
5. **Key Responsibilities** -- The top 5 responsibilities for this role.
6. **Capacity Gap Filled** -- Which specific bottleneck or gap this
   hire resolves. Reference the current team assessment above.
7. **Revenue Impact** -- Is this hire revenue-generating (directly),
   revenue-enabling (frees up revenue-generating capacity), or
   operational (keeps things running)? Estimate the revenue impact
   where possible.
8. **Affordability Check** -- Based on the financial data, can the
   business afford this hire at the point the trigger fires? If not,
   what revenue or margin improvement is needed first?

---

## HIRING PRIORITY TIERS

Group all hires into tiers:

### Tier 1: Immediate / Critical (Next 0-6 Months)
Hires needed to relieve current bottlenecks or unlock near-term
growth. The business may already be past the trigger point.

### Tier 2: Growth-Stage (6-18 Months)
Hires that support the next phase of scaling. Triggers are approaching
or will fire based on current growth trajectory.

### Tier 3: Scale-Stage (18-36 Months)
Hires needed for 5x-10x scale. These are future hires to plan for
but not recruit yet.

---

## HIRE-VS-AUTOMATE ANALYSIS

For each potential hire, briefly assess whether the role could be
partially or fully replaced by automation or outsourcing:
- If automation is viable, recommend it instead and note the cost
  comparison.
- If outsourcing is viable (e.g., fractional CFO instead of full-time),
  note the threshold at which full-time becomes more cost-effective.

---

## HIRING BUDGET PROJECTION

Provide a cumulative hiring cost projection:

| Timeline | Role(s) Added | Incremental Monthly Cost | Cumulative Monthly Payroll | Revenue Required to Sustain |
|----------|--------------|--------------------------|---------------------------|---------------------------|

---

## ORGANIZATIONAL EVOLUTION

Describe how the org chart evolves across three stages:
1. **Current state** -- Today's structure.
2. **After Tier 1 hires** -- Updated structure with immediate hires.
3. **After Tier 2 hires** -- Structure at growth stage.
4. **After Tier 3 hires** -- Structure at full scale.

For each stage, note the reporting lines and management layers.

Format your response with clear markdown headers using `## SECTION_NAME`
markers for each major section.

---

BUSINESS AND FINANCIAL CONTEXT:
{context}
"""
