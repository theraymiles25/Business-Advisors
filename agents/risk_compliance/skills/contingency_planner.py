"""Contingency Planner Skill.

Creates actionable what-if contingency plans for the top identified
business risks, including trigger conditions, response protocols,
recovery timelines, and cost estimates.
"""

from __future__ import annotations


class ContingencyPlanner:
    """Generates detailed contingency plans for the highest-priority business risks.

    Each plan includes trigger conditions, immediate response actions,
    recovery steps, communication protocols, cost estimates, and
    prevention measures.
    """

    SKILL_NAME = "contingency_planner"

    # Common contingency scenario categories
    SCENARIO_CATEGORIES = [
        "Key Person Loss (departure, disability, or death of critical team member)",
        "Major Client Loss (top revenue client churns or significantly reduces spend)",
        "Cash Flow Crisis (inability to meet obligations within 30 days)",
        "Cyber Incident (data breach, ransomware, or system compromise)",
        "Regulatory Action (investigation, fine, or compliance order)",
        "Supply Chain Disruption (critical vendor failure or unavailability)",
        "Market Disruption (competitive threat, technology shift, or demand collapse)",
        "Reputational Crisis (negative press, social media, or legal action)",
        "Natural Disaster / Business Interruption (facility loss or force majeure)",
        "Litigation (lawsuit from client, employee, competitor, or regulator)",
    ]

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for creating contingency plans.

        Args:
            context: Formatted business and financial profile text from the agent.

        Returns:
            A prompt string instructing the LLM to produce detailed contingency
            plans for the top business risks.
        """
        scenario_list = "\n".join(
            f"   {i+1}. {s}" for i, s in enumerate(self.SCENARIO_CATEGORIES)
        )

        return f"""\
Using the business and financial information below, create detailed
**Contingency Plans** for the most critical risks facing this business.

---

### SCENARIO SELECTION

Review the following common contingency scenarios and select the **top 5-7**
most relevant to this specific business, based on its industry, size, structure,
and financial position:

{scenario_list}

You may also identify business-specific scenarios not listed above if they
represent material risks.

---

### CONTINGENCY PLAN FORMAT

For EACH selected scenario, produce a complete contingency plan with the
following structure:

#### SCENARIO: [Name]

**1. Risk Description**
- What happens in this scenario
- Estimated probability (Low / Medium / High)
- Estimated financial impact (quantified in dollars where possible)
- Time to full impact if unmitigated

**2. Early Warning Indicators**
- List 3-5 leading indicators that this risk is materializing
- Define specific thresholds or trigger points for each indicator
- How to monitor these indicators (tools, frequency, responsible party)

**3. Trigger Conditions (When to Activate This Plan)**
- Specific, measurable conditions that activate the contingency plan
- Who has authority to declare the trigger and activate the plan

**4. Immediate Response Actions (First 24-72 Hours)**
- Numbered, step-by-step actions in priority order
- Who is responsible for each action
- Resources needed (financial, human, technological)
- Decision checkpoints

**5. Communication Plan**
- Internal stakeholders: who to notify, when, and how
- External stakeholders: clients, vendors, partners, regulators
- Public/media response (if applicable)
- Communication templates or talking points

**6. Recovery Steps and Timeline**
- Week 1 actions
- Week 2-4 actions
- Month 2-3 actions
- Return-to-normal criteria

**7. Financial Impact and Recovery Budget**
- Estimated direct costs of the event
- Estimated indirect costs (lost revenue, opportunity cost)
- Recovery budget needed
- Insurance coverage that applies (if any)
- Cash reserve requirements

**8. Prevention Measures**
- Actions that can be taken NOW to reduce the probability of this scenario
- Estimated cost of prevention vs. estimated cost of the event
- ROI of prevention investment

---

### CONTINGENCY PLAN SUMMARY TABLE

After all plans, provide a summary table:

| Scenario | Probability | Impact ($) | Response Time | Recovery Time | Prevention Cost |
|----------|-------------|-----------|---------------|---------------|----------------|

---

### BUSINESS CONTINUITY RECOMMENDATIONS

Conclude with:
1. **Top 3 Immediate Investments** to improve overall resilience
2. **Annual Contingency Review Cadence** -- when and how to update these plans
3. **Tabletop Exercise Schedule** -- recommended practice drills

Format your response with clear markdown headers for each scenario.

---

BUSINESS CONTEXT:
{context}
"""
