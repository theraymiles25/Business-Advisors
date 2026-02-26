"""Stakeholder Mapper Skill.

Maps all key stakeholders -- owners, partners, key employees, investors,
advisors, key clients -- and assesses organizational dependencies and
key-person risk.
"""

from __future__ import annotations


class StakeholderMapper:
    """Maps and assesses all key stakeholders and their relationships."""

    SKILL_NAME = "stakeholder_mapper"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for stakeholder mapping.

        Args:
            context: Formatted business profile text from the agent.

        Returns:
            A prompt string instructing the LLM to produce a full
            stakeholder map with dependency analysis.
        """
        return f"""\
Analyze the following business information and produce a detailed
**Stakeholder Map** covering all internal and external stakeholders.

---

### INTERNAL STAKEHOLDERS

For each person or role identified (or reasonably inferred), provide:

1. **Name / Role** -- Individual name if known, otherwise the role title.
2. **Stakeholder Type** -- Owner, Co-founder, Executive, Key Employee,
   Board Member, Advisor, Investor.
3. **Responsibilities** -- Primary areas of accountability.
4. **Influence Level** -- High / Medium / Low -- how much they shape
   strategy and day-to-day decisions.
5. **Replaceability** -- Easy / Moderate / Difficult / Critical
   (single point of failure).
6. **Key Relationships** -- Which other stakeholders or external parties
   do they connect the business to?

Group them into:
- **Leadership & Ownership** -- founders, owners, C-suite.
- **Core Team** -- key functional leads (sales, delivery, ops, finance, tech).
- **Advisors & Board** -- formal or informal advisors, board members, mentors.
- **Investors** -- angel investors, VCs, silent partners, lenders.

---

### EXTERNAL STAKEHOLDERS

Identify key external parties and their role:

1. **Key Clients** -- clients who represent significant revenue, strategic
   importance, or referral power.  Note concentration risk.
2. **Strategic Partners** -- firms or individuals the business depends on
   for delivery, technology, or market access.
3. **Vendors & Suppliers** -- critical vendors without easy substitutes.
4. **Referral Sources** -- people or organizations that consistently
   drive new business.
5. **Industry Connections** -- associations, communities, or networks
   the business is active in.

---

### DEPENDENCY & RISK ANALYSIS

After mapping all stakeholders, assess:

1. **Key-Person Risk** -- Is the business overly dependent on any single
   individual? What would happen if that person left tomorrow?
   Rate the overall key-person risk as Critical / High / Moderate / Low.

2. **Knowledge Concentration** -- Where does institutional knowledge live?
   Is it documented or locked in one person's head?

3. **Relationship Concentration** -- Are client relationships, partner
   relationships, or vendor relationships held by a single person?

4. **Succession Readiness** -- For each critical role, is there a
   realistic backup or succession path?

5. **Organizational Gaps** -- Which roles or capabilities are missing
   that the business needs at its current stage?

---

### STAKEHOLDER ENGAGEMENT RECOMMENDATIONS

Provide 3-5 actionable recommendations to:
- Reduce key-person and relationship concentration risk.
- Fill organizational gaps.
- Strengthen the advisory or governance structure.
- Improve stakeholder communication and alignment.

Format your response with clear markdown headers and sub-headers.

---

BUSINESS CONTEXT:
{context}
"""
