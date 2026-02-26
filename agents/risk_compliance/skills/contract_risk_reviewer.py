"""Contract Risk Reviewer Skill.

Flags common contract risks including auto-renewal clauses, liability
provisions, intellectual property ownership, termination terms, and
other clauses that could create unexpected exposure.
"""

from __future__ import annotations


class ContractRiskReviewer:
    """Reviews common contract risks and flags clauses requiring attention.

    Analyzes typical contract structures for the business's industry and
    identifies clauses that create hidden liability, limit flexibility,
    or expose the business to disproportionate risk.
    """

    SKILL_NAME = "contract_risk_reviewer"

    # Common high-risk contract clauses organized by category
    RISK_CATEGORIES = {
        "Auto-Renewal & Term": [
            "Automatic renewal clauses with narrow cancellation windows",
            "Evergreen contracts without clear termination rights",
            "Long lock-in periods with steep early termination fees",
            "Notice periods that are easy to miss",
        ],
        "Liability & Indemnification": [
            "Unlimited liability exposure",
            "One-sided indemnification obligations",
            "Waiver of consequential damages protection",
            "Hold harmless clauses that shift risk disproportionately",
            "Missing or inadequate limitation of liability caps",
        ],
        "Intellectual Property": [
            "Work-for-hire clauses that transfer IP ownership unexpectedly",
            "Broad IP assignment clauses in employment/contractor agreements",
            "Missing IP ownership definitions in collaborative projects",
            "License grants that are overly broad or irrevocable",
            "Background IP not properly carved out",
        ],
        "Termination & Exit": [
            "Termination for convenience clauses (unilateral)",
            "Inadequate transition or wind-down provisions",
            "Data portability limitations after contract end",
            "Non-compete clauses that restrict future business",
            "Restrictive covenant scope that is overbroad",
        ],
        "Payment & Financial": [
            "Net-60 or Net-90 payment terms creating cash flow risk",
            "Penalty clauses for late delivery or SLA breaches",
            "Scope creep without change order provisions",
            "Price escalation clauses without caps",
            "Missing most-favored-nation (MFN) clauses",
        ],
        "Data & Privacy": [
            "Inadequate data processing agreements (DPAs)",
            "Missing data breach notification obligations",
            "Unclear data ownership after contract termination",
            "Insufficient sub-processor controls",
            "Cross-border data transfer issues",
        ],
        "Dispute Resolution": [
            "Unfavorable jurisdiction or venue selection",
            "Mandatory arbitration with biased forum selection",
            "Waiver of jury trial rights",
            "Prevailing party attorney fee provisions",
            "Class action waiver implications",
        ],
        "Force Majeure & Continuity": [
            "Narrow or missing force majeure definitions",
            "No pandemic or epidemic carve-outs",
            "Missing business continuity obligations",
            "Inadequate insurance requirements",
        ],
    }

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for reviewing contract risks.

        Args:
            context: Formatted business and financial profile text from the agent.

        Returns:
            A prompt string instructing the LLM to identify and flag common
            contract risks relevant to the business.
        """
        category_desc = ""
        for category, clauses in self.RISK_CATEGORIES.items():
            clause_list = "\n".join(f"      - {c}" for c in clauses)
            category_desc += f"\n**{category}:**\n{clause_list}\n"

        return f"""\
Using the business information below, perform a comprehensive **Contract Risk
Review** to identify potential contract-related exposures based on the business's
likely contractual relationships.

---

### CONTRACT TYPES TO ASSESS

Based on this business's industry, size, and operations, identify all likely
contract types in play:

1. **Client/Customer Contracts** -- service agreements, MSAs, SOWs, SaaS terms
2. **Vendor/Supplier Contracts** -- software licenses, SaaS subscriptions,
   hosting, professional services
3. **Employment Agreements** -- offer letters, employment contracts, NDAs,
   non-competes, IP assignment
4. **Contractor/Freelancer Agreements** -- independent contractor agreements,
   consulting agreements
5. **Partnership/Channel Agreements** -- referral agreements, reseller
   agreements, joint ventures
6. **Lease Agreements** -- office space, equipment, vehicle
7. **Insurance Policies** -- coverage terms, exclusions, claim procedures
8. **Regulatory/Compliance Agreements** -- BAAs, DPAs, data sharing agreements

---

### RISK AREAS TO FLAG

For each contract type, evaluate risks in these categories:
{category_desc}

---

### ANALYSIS FORMAT

For EACH contract type identified as relevant:

**1. Contract Type and Typical Structure**
- Description of the contract relationship
- Typical contract structure for this industry
- Number of such contracts the business likely maintains

**2. Risk Flags** -- For each identified risk:
- **Clause/Issue:** What to watch for
- **Risk Level:** CRITICAL / HIGH / MEDIUM / LOW
- **Potential Exposure:** Financial or operational impact if the clause
  is unfavorable
- **What Good Looks Like:** The ideal contract language or protection
- **Red Flags:** Specific language that signals danger
- **Recommended Action:** Negotiate, remove, cap, or accept with awareness

**3. Contract Hygiene Assessment**
- Are contracts likely documented or informal (handshake)?
- Are contracts stored centrally and tracked for renewal dates?
- Is legal review part of the contract execution process?

---

### SUMMARY DELIVERABLES

**Contract Risk Heat Map:**

| Contract Type | # of Risk Areas | Top Risk | Severity | Action Needed |
|---------------|----------------|----------|----------|--------------|

**Priority Actions:**
1. Top 5 contract risks to address immediately
2. Contract management improvements needed
3. Recommended contract templates or standard terms to develop
4. Legal review budget recommendation

**Contract Management Best Practices:**
- Renewal tracking and calendar management
- Standard clause library / playbook
- Escalation procedures for non-standard terms
- Annual contract audit process

Format your response with clear markdown headers.

---

BUSINESS CONTEXT:
{context}
"""
