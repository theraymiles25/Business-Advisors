"""IP Protection Advisor Skill.

Assesses the business's intellectual property portfolio and protection
strategy across trademarks, copyrights, trade secrets, patents, and
domain names, identifying gaps and recommending protective actions.
"""

from __future__ import annotations


class IPProtectionAdvisor:
    """Evaluates intellectual property protection posture and recommends strategies.

    Analyzes the business's IP assets across trademarks, copyrights,
    trade secrets, patents, and digital assets, identifying unprotected
    or under-protected intellectual property and recommending cost-effective
    protection strategies.
    """

    SKILL_NAME = "ip_protection_advisor"

    # IP protection categories with descriptions
    IP_CATEGORIES = {
        "Trademarks": {
            "description": (
                "Brand names, logos, slogans, product names, distinctive "
                "colors, sounds, or packaging that identify the source of "
                "goods or services."
            ),
            "protection_mechanisms": [
                "Federal trademark registration (USPTO)",
                "State trademark registration",
                "Common law trademark rights (through use)",
                "International trademark registration (Madrid Protocol)",
                "Trademark monitoring and enforcement",
            ],
            "typical_cost_range": "$250-$750 per class (filing) + attorney fees $1,000-$3,000",
        },
        "Copyrights": {
            "description": (
                "Original creative works including website content, marketing "
                "materials, software code, training materials, photographs, "
                "videos, documentation, and databases."
            ),
            "protection_mechanisms": [
                "Copyright registration with US Copyright Office",
                "Work-for-hire documentation in employment/contractor agreements",
                "Copyright notices on published works",
                "DMCA takedown procedures for infringement",
                "Content licensing agreements",
            ],
            "typical_cost_range": "$45-$65 per registration (online filing)",
        },
        "Trade Secrets": {
            "description": (
                "Confidential business information that provides competitive "
                "advantage: customer lists, pricing strategies, algorithms, "
                "processes, formulas, supplier relationships, financial data, "
                "and business strategies."
            ),
            "protection_mechanisms": [
                "Non-Disclosure Agreements (NDAs) with employees and third parties",
                "Non-compete and non-solicitation agreements",
                "Access controls and information security measures",
                "Employee onboarding/offboarding procedures",
                "Trade secret identification and classification",
                "Defend Trade Secrets Act (DTSA) compliance",
            ],
            "typical_cost_range": "$500-$5,000 for NDA/policy drafting",
        },
        "Patents": {
            "description": (
                "Novel inventions, processes, machines, compositions of matter, "
                "or improvements thereof. Includes utility patents, design "
                "patents, and provisional applications."
            ),
            "protection_mechanisms": [
                "Provisional patent application (12-month placeholder)",
                "Utility patent application",
                "Design patent application",
                "Patent search and freedom-to-operate analysis",
                "International patent protection (PCT)",
            ],
            "typical_cost_range": "$5,000-$15,000+ per patent (filing + attorney)",
        },
        "Digital Assets & Domain Names": {
            "description": (
                "Domain names, social media handles, app store listings, "
                "SEO equity, and other digital properties that represent "
                "or protect the brand online."
            ),
            "protection_mechanisms": [
                "Domain name registration and renewal management",
                "Defensive domain registration (common misspellings, TLDs)",
                "Social media handle reservation across platforms",
                "UDRP (Uniform Domain-Name Dispute-Resolution Policy)",
                "Brand monitoring services for online infringement",
            ],
            "typical_cost_range": "$10-$50 per domain/year; monitoring $50-$500/month",
        },
    }

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for assessing IP protection posture.

        Args:
            context: Formatted business and financial profile text from the agent.

        Returns:
            A prompt string instructing the LLM to produce a comprehensive
            IP protection assessment and strategy recommendation.
        """
        category_desc = ""
        for cat, info in self.IP_CATEGORIES.items():
            mechanisms = "\n".join(f"      - {m}" for m in info["protection_mechanisms"])
            category_desc += (
                f"\n**{cat}:**\n"
                f"   {info['description']}\n"
                f"   Protection Mechanisms:\n{mechanisms}\n"
                f"   Typical Cost: {info['typical_cost_range']}\n"
            )

        return f"""\
Using the business information below, perform a comprehensive **Intellectual
Property Protection Assessment** to identify IP assets, evaluate current
protection levels, and recommend a cost-effective IP strategy.

---

### IP CATEGORIES TO EVALUATE
{category_desc}

---

### STEP 1: IP ASSET INVENTORY

Based on the business profile, identify all likely intellectual property assets:

For EACH identified IP asset:
- **Asset Name/Description** -- what the IP asset is
- **Category** -- Trademark / Copyright / Trade Secret / Patent / Digital Asset
- **Business Value** -- How critical this asset is to the business
  (Essential / Important / Moderate / Minor)
- **Current Protection Status** -- Protected / Partially Protected /
  Unprotected / Unknown
- **Risk of Loss** -- What happens if this IP is lost, stolen, or infringed

---

### STEP 2: PROTECTION GAP ANALYSIS

For each IP category, assess:

1. **Assets Identified** in this category
2. **Current Protection Level** (1-5 scale)
   - 1: No protection measures in place
   - 2: Minimal/informal protection
   - 3: Basic legal protections filed
   - 4: Comprehensive protection program
   - 5: Fully protected with monitoring and enforcement
3. **Gaps** -- Specific protection measures that are missing
4. **Risk Exposure** -- Consequences of the gap (financial, competitive,
   operational)
5. **Recommended Actions** -- Specific steps to close the gap
6. **Estimated Cost** -- Cost to implement recommended protections
7. **Priority** -- CRITICAL / HIGH / MEDIUM / LOW

---

### STEP 3: IP PROTECTION SCORECARD

| Category | Assets Found | Protection Level (1-5) | Key Gap | Priority | Est. Cost |
|----------|-------------|----------------------|---------|----------|----------|

**Overall IP Protection Score: X/100**

---

### STEP 4: IP PROTECTION ROADMAP

**Phase 1: Foundation (0-30 days) -- Quick Wins**
- NDA templates for employees and contractors
- Trade secret identification and basic access controls
- Domain name audit and defensive registrations
- Copyright notices on existing content

**Phase 2: Core Protection (1-3 months)**
- Trademark search and filing for primary brand assets
- IP assignment clauses in all employment/contractor agreements
- Trade secret policy and classification system
- Copyright registration for key works

**Phase 3: Comprehensive Program (3-6 months)**
- Brand monitoring and enforcement procedures
- IP audit of all vendor and partner agreements
- Employee IP training program
- Patent assessment (if applicable)

**Phase 4: Ongoing Management (6-12 months)**
- Regular IP portfolio review cadence
- Renewal tracking and management
- Competitive IP landscape monitoring
- IP valuation for business planning

Include estimated total annual IP protection budget.

---

### STEP 5: COMMON IP MISTAKES TO AVOID

List the top 5-7 most common IP mistakes businesses like this one make,
and how to avoid each.

Format your response with clear markdown headers and tables.

---

BUSINESS CONTEXT:
{context}
"""
