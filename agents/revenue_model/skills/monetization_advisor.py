"""Monetization Advisor Skill.

Identifies untapped revenue potential from the business's existing assets --
data, expertise, audience, intellectual property, and adjacent capabilities --
and provides actionable monetization strategies with estimated revenue impact.
"""

from __future__ import annotations


class MonetizationAdvisor:
    """Suggests untapped revenue from existing business assets."""

    SKILL_NAME = "monetization_advisor"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for monetization opportunity analysis.

        Args:
            context: Formatted business and financial profile text from the
                     agent.

        Returns:
            A prompt string instructing the LLM to identify and evaluate
            monetization opportunities from existing assets.
        """
        return f"""\
Analyze the following business information and identify every viable
**Monetization Opportunity** from the business's existing assets,
capabilities, relationships, and market position. Focus on revenue that
can be generated WITHOUT building an entirely new business -- leverage
what already exists.

---

## ASSET_INVENTORY

First, catalog the business's monetizable assets across five categories:

### 1. Data & Analytics Assets
- What data does the business collect through normal operations?
- Is there proprietary data that others would pay to access?
- Can operational data be aggregated, anonymized, or benchmarked?
- Are there analytics capabilities that could be offered as a service?

### 2. Expertise & Knowledge Assets
- What specialized knowledge do the team members possess?
- Are there proprietary processes, frameworks, or methodologies?
- Could this expertise be packaged as courses, certifications,
  workshops, books, or templates?
- Is there consulting or advisory capacity beyond current offerings?

### 3. Audience & Community Assets
- Does the business have an engaged customer base, email list,
  social following, or community?
- Could this audience be monetized via sponsorships, partnerships,
  affiliate programs, or co-marketing?
- Is there potential for a membership or community model?

### 4. Intellectual Property Assets
- Does the business own software, tools, frameworks, processes, or
  brand equity that could be licensed?
- Is there potential for white-labeling, franchising, or technology
  licensing?
- Are there patents, trademarks, or trade secrets with commercial
  value beyond current use?

### 5. Adjacent Service & Product Assets
- What complementary services could be offered to existing customers?
- Are there upstream or downstream value chain opportunities?
- Could the business act as a marketplace or platform connecting
  its customers with other providers?
- Are there add-on, premium, or concierge versions of current
  offerings?

---

## MONETIZATION_OPPORTUNITIES

For EACH identified opportunity, provide:

1. **Opportunity Name** -- clear, descriptive label.
2. **Asset Category** -- which of the five categories above.
3. **Description** -- what it is and how it generates revenue.
4. **Revenue Model** -- how the business would charge (subscription,
   licensing, per-use, commission, etc.).
5. **Target Customer** -- who would pay for this (existing customers,
   new segment, partners, etc.).
6. **Revenue Potential** -- Low (<$25K/yr), Medium ($25K-$100K/yr),
   High ($100K-$500K/yr), or Very High (>$500K/yr). Justify the
   estimate.
7. **Time to First Revenue** -- Quick (<30 days), Short (1-3 months),
   Medium (3-6 months), Long (6-12 months).
8. **Required Investment** -- estimated cost and resource requirements
   to launch.
9. **Strategic Alignment** -- how well does this fit with the core
   business strategy? (High / Medium / Low)
10. **Cannibalization Risk** -- could this erode existing revenue
    streams? (None / Low / Medium / High)
11. **Competitive Moat** -- is this opportunity defensible?
12. **Implementation Complexity** -- Easy / Moderate / Complex.

---

## OPPORTUNITY_RANKING

Present a prioritized ranking of all opportunities using a scoring matrix:

| Rank | Opportunity | Revenue Potential | Time to Revenue | Investment | Alignment | Score |

Score each dimension 1-5 and compute a weighted total (suggested weights:
Revenue Potential 30%, Time to Revenue 25%, Low Investment 20%,
Strategic Alignment 25%).

---

## TOP_3_DEEP_DIVES

For the top 3 ranked opportunities, provide an implementation brief:

1. **Go-to-Market Plan** -- how to launch, target, and sell.
2. **Pricing Approach** -- specific pricing structure and rationale.
3. **Minimum Viable Offering** -- the simplest version to test the
   market.
4. **Key Milestones** -- 30-60-90 day plan.
5. **Success Metrics** -- KPIs to track.
6. **Kill Criteria** -- when to abandon if not working.

---

## MONETIZATION_STRATEGY_SUMMARY

1. **Total Addressable Monetization** -- aggregate revenue potential
   from all identified opportunities.
2. **Quick Wins** -- opportunities that can generate revenue within
   30 days.
3. **Portfolio Approach** -- recommended combination of opportunities
   for balanced risk/reward.
4. **Sequencing** -- which to pursue first, second, third and why.
5. **Resource Requirements** -- total investment needed to pursue the
   recommended portfolio.

---

BUSINESS CONTEXT:
{context}
"""
