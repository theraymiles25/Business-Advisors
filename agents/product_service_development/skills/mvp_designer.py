"""MVP Designer Skill.

Designs minimum viable versions of new offerings -- the smallest possible
version that tests the core value hypothesis with real customers while
minimising investment and risk.
"""

from __future__ import annotations


class MVPDesigner:
    """Designs lean MVPs for proposed new offerings with testable hypotheses."""

    SKILL_NAME = "mvp_designer"

    # MVP types ordered from lightest to heaviest investment.
    MVP_TYPES = [
        "landing_page",      # Gauge interest before building anything
        "concierge",         # Deliver manually to a few customers
        "wizard_of_oz",      # Appear automated but delivered manually
        "pilot_program",     # Limited rollout to select customers
        "single_feature",    # Build only the core feature
        "piecemeal",         # Assemble from existing tools / services
    ]

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for designing MVPs.

        Args:
            context: Formatted business and financial profile text from the
                     agent, including current offerings, capabilities, and
                     any identified adjacent opportunities.

        Returns:
            A prompt string instructing the LLM to design MVPs for the
            most promising new offering ideas.
        """
        return f"""\
Based on the business context below -- including current offerings,
capabilities, customer segments, and any adjacent opportunities previously
identified -- design **Minimum Viable Product/Service (MVP)** plans for
the top 2-4 most promising new offering ideas.

---

### MVP DESIGN PHILOSOPHY

Follow these lean principles:
- **Test the riskiest assumption first**: Identify the single most critical
  assumption that must be true for the offering to succeed, and design the
  MVP to validate that assumption specifically.
- **Minimise time to first customer feedback**: The MVP should be deliverable
  in weeks, not months.
- **Maximise learning per dollar spent**: Every element of the MVP should
  exist to generate a learning signal.
- **Leverage existing assets**: Use the business's current capabilities,
  tools, customer relationships, and brand wherever possible.
- **Define success criteria before building**: Know exactly what a "pass"
  and "fail" look like before investing.

### MVP TYPES TO CONSIDER

Choose the lightest MVP type that adequately tests the hypothesis:

1. **Landing Page MVP**: Create a page describing the offering and measure
   sign-up interest before building anything.
2. **Concierge MVP**: Manually deliver the service to 3-5 early customers
   to validate willingness to pay and satisfaction.
3. **Wizard of Oz MVP**: Present an automated-looking experience but
   fulfill it manually behind the scenes.
4. **Pilot Program MVP**: Offer a limited version to a select group of
   existing customers at a reduced price.
5. **Single-Feature MVP**: Build only the core feature that delivers the
   primary value; defer everything else.
6. **Piecemeal MVP**: Assemble the offering from existing tools, services,
   or third-party components with minimal custom work.

---

### OUTPUT FORMAT

For each new offering idea, produce a block structured exactly as follows:

## MVP_DESIGN_START
**Offering Concept**: [Name and 1-sentence description]
**MVP Type**: [Landing Page / Concierge / Wizard of Oz / Pilot / Single-Feature / Piecemeal]

### Core Value Hypothesis
[State the single most important assumption to validate in one clear sentence.
Format: "We believe that [target customer] will [desired action] because
[value proposition], as measured by [metric]."]

### Riskiest Assumption
[What is the biggest unknown that could kill this idea? Why is this the
assumption to test first?]

### MVP Scope
**What IS included** (the minimum):
- [Feature / deliverable 1]
- [Feature / deliverable 2]
- [Feature / deliverable 3]

**What is NOT included** (deferred to v2+):
- [Deferred item 1 and why it can wait]
- [Deferred item 2 and why it can wait]

### Target Early Adopters
- **Profile**: [Who are the ideal first 5-10 customers for this MVP?]
- **Why them**: [Why they are most likely to engage and give honest feedback]
- **How to reach them**: [Specific outreach approach]
- **From existing base?**: [Yes/No -- can you recruit from current customers?]

### Success Criteria
Define clear pass / fail thresholds BEFORE building:

| Metric                        | Fail       | Pass       | Home Run   |
|-------------------------------|------------|------------|------------|
| [Primary metric, e.g., conversion rate] | < X% | X-Y%  | > Y%       |
| [Secondary metric]            | < X        | X-Y        | > Y        |
| [Qualitative signal]          | [Fail description] | [Pass] | [Exceed] |

### Investment Required
- **Time**: [Person-hours or calendar weeks]
- **Money**: [Estimated direct cost in dollars]
- **People**: [Who from the team needs to be involved and for how long]
- **Tools / Resources**: [Any new tools or accounts needed]

### Timeline
| Phase                | Duration    | Key Activities                     |
|----------------------|-------------|------------------------------------|
| Preparation          | [X days]    | [What happens]                     |
| Build / Setup        | [X days]    | [What happens]                     |
| Early Adopter Outreach| [X days]   | [What happens]                     |
| Delivery / Testing   | [X weeks]   | [What happens]                     |
| Evaluation           | [X days]    | [What happens]                     |
| **Total**            | **[X weeks]**| **Concept to decision**           |

### Key Risks and Mitigations
| Risk                          | Impact   | Mitigation                        |
|-------------------------------|----------|-----------------------------------|
| [Risk 1]                      | [H/M/L]  | [How to reduce this risk]         |
| [Risk 2]                      | [H/M/L]  | [How to reduce this risk]         |
| [Risk 3]                      | [H/M/L]  | [How to reduce this risk]         |

### Go / No-Go Decision Framework
After the MVP period:
- **Go** (proceed to full build): [What signals justify further investment]
- **Iterate** (modify and retest): [What signals suggest a pivot, not a kill]
- **No-Go** (kill the idea): [What signals indicate the idea should be abandoned]
## MVP_DESIGN_END

---

After designing all MVPs, provide a **Priority Ranking** of the MVP
experiments:

1. **Recommended sequence** -- which MVP to run first, second, etc., and why.
2. **Portfolio of bets** -- how the experiments collectively reduce
   uncertainty about the business's growth options.
3. **Resource allocation** -- how to staff and fund the experiments without
   disrupting current operations.
4. **Learning cascade** -- how insights from one MVP inform the next.

Be specific, practical, and grounded in the business's real constraints.
Avoid suggesting MVPs that require capabilities or budgets the business
clearly does not have.

---

BUSINESS CONTEXT:
{context}
"""
