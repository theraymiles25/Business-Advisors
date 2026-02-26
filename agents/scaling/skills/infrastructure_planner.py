"""Infrastructure Planner Skill.

Maps the technology, tools, systems, and operational infrastructure
needed at each growth stage, distinguishing what the business already
has from what must be added or upgraded.
"""

from __future__ import annotations


class InfrastructurePlanner:
    """Maps tech, tools, and systems needed at each growth stage."""

    SKILL_NAME = "infrastructure_planner"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for growth-stage infrastructure planning.

        Args:
            context: Formatted business and financial profile text
                from the agent.

        Returns:
            A prompt string instructing the LLM to produce a phased
            infrastructure plan covering technology, tools, and systems.
        """
        return f"""\
Analyze the following business information and produce a comprehensive
**Infrastructure Plan** that maps the technology, tools, systems, and
operational infrastructure needed at each growth stage.

---

## CURRENT INFRASTRUCTURE AUDIT

Catalog the business's current infrastructure across these categories.
For each item, note the tool/system name, what it is used for, its
current adequacy (sufficient, strained, or inadequate), and its
scalability ceiling.

1. **CRM and Sales Tools** -- Customer relationship management,
   pipeline tracking, quoting, proposals.
2. **Project and Task Management** -- Work tracking, project delivery,
   collaboration.
3. **Communication** -- Internal team communication, client
   communication, video conferencing.
4. **Financial Systems** -- Accounting, invoicing, expense tracking,
   payroll, financial reporting.
5. **Marketing and Lead Generation** -- Website, email marketing,
   social media, SEO, analytics.
6. **Operations and Workflow** -- Process automation, document
   management, knowledge bases, SOPs.
7. **Data and Analytics** -- Reporting dashboards, business
   intelligence, data storage.
8. **Security and Compliance** -- Access management, data protection,
   backup, compliance tools.
9. **HR and People** -- Hiring, onboarding, performance management,
   training.
10. **Physical Infrastructure** -- Office space, equipment, hardware.

If a category has no current tool, note it as a gap.

---

## INFRASTRUCTURE AT 2x SCALE

For each category above, specify:
- **Keep** -- Tools that remain adequate at 2x.
- **Upgrade** -- Tools that need a higher tier, more seats, or
  configuration changes. Note the cost delta.
- **Add** -- New tools or systems needed that do not exist today.
  Recommend specific products with approximate pricing.
- **Replace** -- Tools that should be replaced entirely because they
  cannot scale. Recommend replacements.

Estimate the total incremental infrastructure cost at 2x (monthly
and annual).

---

## INFRASTRUCTURE AT 5x SCALE

Same structure as 2x, with additional focus on:
- **Integration Layer** -- At 5x, systems must talk to each other.
  Identify critical integrations between tools and recommend an
  integration strategy (native integrations, iPaaS like Zapier/Make,
  or custom API work).
- **Data Infrastructure** -- At 5x, the business likely needs a
  centralized data strategy. Recommend a data warehouse or BI
  platform if not already in place.
- **Security Posture** -- At 5x, assess whether the business needs
  formal security practices (e.g., SSO, audit logging, vendor
  security reviews).

Estimate the total incremental infrastructure cost at 5x.

---

## INFRASTRUCTURE AT 10x SCALE

Same structure as 5x, with additional focus on:
- **Enterprise Readiness** -- If serving larger clients at 10x, what
  infrastructure is needed to meet enterprise procurement requirements
  (security certifications, SLAs, uptime guarantees)?
- **Platform vs. Point Solutions** -- At 10x, should the business
  consolidate onto a platform (e.g., HubSpot, Salesforce ecosystem)
  or maintain best-of-breed point solutions? Argue the trade-offs.
- **Custom Development** -- At what point does the business need
  custom-built tools or internal development capacity?

Estimate the total incremental infrastructure cost at 10x.

---

## INFRASTRUCTURE INVESTMENT SUMMARY

Provide a summary table:

| Category | Current Monthly Cost | 2x Monthly Cost | 5x Monthly Cost | 10x Monthly Cost |
|----------|---------------------|-----------------|-----------------|------------------|

---

## MIGRATION AND IMPLEMENTATION PRIORITIES

Rank infrastructure changes by urgency and impact:

| Priority | Change | Category | Growth Stage | Est. Cost | Implementation Time | Impact |
|----------|--------|----------|-------------|-----------|--------------------|---------

---

## INFRASTRUCTURE ROADMAP

Lay out a phased implementation plan:
- **Phase 1 (Now - 2x):** Must-have upgrades and additions.
- **Phase 2 (2x - 5x):** Integration and data layer buildout.
- **Phase 3 (5x - 10x):** Enterprise readiness and platform
  consolidation.

For each phase, include estimated timeline and budget.

Format your response with clear markdown headers using `## SECTION_NAME`
markers for each major section.

---

BUSINESS AND FINANCIAL CONTEXT:
{context}
"""
