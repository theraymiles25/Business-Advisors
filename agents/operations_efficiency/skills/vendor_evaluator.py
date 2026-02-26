"""Vendor Evaluator Skill.

Assesses vendors and suppliers on cost, reliability, quality,
responsiveness, and identifies alternatives and optimisation
opportunities.
"""

from __future__ import annotations


class VendorEvaluator:
    """Evaluates vendor relationships for cost, reliability, and alternatives."""

    SKILL_NAME = "vendor_evaluator"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for vendor and supplier assessment.

        Args:
            context: Formatted business and financial profile text from the
                     agent, including vendors_and_partners data when available.

        Returns:
            A prompt string instructing the LLM to assess all vendor
            relationships and identify optimisation opportunities.
        """
        return f"""\
Using the business information below, conduct a comprehensive
**Vendor & Supplier Assessment**.  Where the vendor list is not
explicitly provided, infer likely vendors from the business type,
industry, tool stack, and operational context.

---

## VENDOR_ASSESSMENT

### Vendor Inventory

| Vendor/Supplier | Category | Service Provided | Est. Annual Spend | Contract Type | Criticality |
|-----------------|----------|-----------------|-------------------|---------------|-------------|
| ...             | ...      | ...             | ...               | Monthly / Annual / Per-use / None | Essential / Important / Nice-to-have |

**Categories:** Technology/SaaS, Professional Services, Freelancers/
Contractors, Facilities, Insurance, Financial Services, Marketing/
Advertising, Logistics/Shipping, Raw Materials, Utilities, Other.

---

### Vendor Scorecard

Rate each vendor on a 1-5 scale:

| Vendor | Cost Value | Reliability | Quality | Responsiveness | Flexibility | Overall Score |
|--------|-----------|-------------|---------|----------------|-------------|---------------|
| ...    | ...       | ...         | ...     | ...            | ...         | X.X / 5.0     |

**Scoring criteria:**
- **Cost Value (1-5):** Price relative to market rate and value delivered.
- **Reliability (1-5):** Consistency of delivery, uptime, meeting deadlines.
- **Quality (1-5):** Output quality relative to expectations and standards.
- **Responsiveness (1-5):** Speed and helpfulness of support/communication.
- **Flexibility (1-5):** Willingness to accommodate changes, custom needs.

---

### Dependency Risk Analysis

| Vendor | Dependency Level | Switching Cost | Alternatives Available | Risk Rating |
|--------|-----------------|----------------|----------------------|-------------|
| ...    | High / Medium / Low | High / Medium / Low | Many / Few / None | Critical / Moderate / Low |

Flag vendors that represent **single points of failure** -- where losing
the vendor would significantly disrupt operations with no ready alternative.

---

### Cost Optimisation Opportunities

| # | Opportunity | Current Spend | Target Spend | Savings | Method |
|---|------------|---------------|-------------|---------|--------|
| 1 | ...        | $X/yr         | $X/yr       | $X/yr   | Renegotiate / Switch / Consolidate / Downgrade |

Consider:
- Volume discounts or annual commitment savings
- Bundling services with fewer vendors
- Switching to more cost-effective alternatives
- Renegotiating based on market rates
- Eliminating underutilised vendor services

---

### Alternative Vendor Options

For each high-spend or high-risk vendor, identify 1-2 alternatives:

| Current Vendor | Alternative 1 | Alternative 2 | Switching Considerations |
|---------------|---------------|---------------|------------------------|
| ...           | Name (Est. cost) | Name (Est. cost) | Migration effort, feature gaps, etc. |

---

### Vendor Management Recommendations

1. **Relationship improvements** for retained vendors.
2. **Contract renegotiation** targets and timing.
3. **Vendor consolidation** opportunities.
4. **New vendor evaluation** priorities.
5. **Risk mitigation** actions for critical dependencies.

### Total Vendor Spend Summary

- **Total estimated annual vendor spend:** $X
- **Vendor spend as % of revenue:** X%
- **Potential annual savings identified:** $X
- **Savings as % of current vendor spend:** X%

---

BUSINESS CONTEXT:
{context}
"""
