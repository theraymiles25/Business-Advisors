"""Insurance Gap Analyzer Skill.

Maps current insurance coverage against recommended coverage for the
business type, industry, and risk profile, identifying gaps and
prioritizing coverage acquisition.
"""

from __future__ import annotations


class InsuranceGapAnalyzer:
    """Analyzes insurance coverage adequacy and identifies protection gaps.

    Compares existing or inferred coverage against industry-recommended
    insurance types and limits, quantifying the financial exposure from
    uninsured or underinsured risks.
    """

    SKILL_NAME = "insurance_gap_analyzer"

    # Common business insurance types with descriptions
    COVERAGE_TYPES = {
        "General Liability (GL)": (
            "Covers third-party bodily injury, property damage, and advertising "
            "injury claims. Essential for virtually all businesses."
        ),
        "Professional Liability / E&O": (
            "Errors & Omissions coverage for claims arising from professional "
            "services, advice, or failure to deliver promised results."
        ),
        "Cyber Liability": (
            "Covers data breach response costs, ransomware payments, business "
            "interruption from cyber events, and regulatory fines."
        ),
        "Directors & Officers (D&O)": (
            "Protects company leadership from personal liability for decisions "
            "and actions taken in their roles."
        ),
        "Workers Compensation": (
            "Mandatory in most states for businesses with employees. Covers "
            "workplace injuries and occupational illnesses."
        ),
        "Business Interruption / Income": (
            "Replaces lost income and covers operating expenses when the "
            "business cannot operate due to a covered event."
        ),
        "Key Person Insurance": (
            "Life or disability insurance on individuals critical to business "
            "operations, funded by and payable to the company."
        ),
        "Commercial Property": (
            "Covers owned or leased business property, equipment, inventory, "
            "and improvements against damage or loss."
        ),
        "Commercial Auto": (
            "Covers vehicles owned or used for business purposes, including "
            "liability and physical damage."
        ),
        "Umbrella / Excess Liability": (
            "Extends the limits of underlying liability policies, providing "
            "additional protection against catastrophic claims."
        ),
        "Employment Practices Liability (EPLI)": (
            "Covers claims related to wrongful termination, discrimination, "
            "harassment, and other employment-related issues."
        ),
        "Product Liability": (
            "Covers claims of injury or damage caused by products the business "
            "manufactures, distributes, or sells."
        ),
        "Trade Credit Insurance": (
            "Protects against customer non-payment of invoices, especially "
            "for businesses with significant accounts receivable."
        ),
        "Fidelity Bond / Crime Insurance": (
            "Covers losses from employee theft, fraud, forgery, and other "
            "dishonest acts."
        ),
    }

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for analyzing insurance coverage gaps.

        Args:
            context: Formatted business and financial profile text from the agent.

        Returns:
            A prompt string instructing the LLM to produce a comprehensive
            insurance gap analysis mapping current vs recommended coverage.
        """
        coverage_list = ""
        for ctype, desc in self.COVERAGE_TYPES.items():
            coverage_list += f"- **{ctype}:** {desc}\n"

        return f"""\
Using the business and financial information below, perform a comprehensive
**Insurance Gap Analysis** that maps current coverage against recommended
protection for this business.

---

### INSURANCE COVERAGE TYPES TO EVALUATE

{coverage_list}

---

### STEP 1: CURRENT COVERAGE ASSESSMENT

Based on the business profile (type, industry, size, operations), infer the
most likely current insurance coverage. If specific insurance information is
provided, use it. Otherwise, estimate based on:
- Business entity type and typical practices
- Industry norms
- Regulatory requirements (e.g., mandatory workers comp)
- Common gaps for businesses at this stage

For each coverage type, state:
- **Status:** Likely Covered / Likely Not Covered / Unknown / Required by Law
- **Estimated Current Limits:** If covered, typical limits for this business size
- **Basis for Estimate:** Why you believe this coverage is or is not in place

---

### STEP 2: RECOMMENDED COVERAGE

For each insurance type, determine:
1. **Recommended:** Yes (Essential) / Yes (Strongly Advised) / Conditional /
   Not Needed
2. **Recommended Limits** -- Minimum and optimal coverage amounts, calibrated
   to the business's revenue, assets, and risk profile
3. **Rationale** -- Why this coverage level is appropriate
4. **Annual Premium Estimate** -- Typical range for this business profile

---

### STEP 3: GAP IDENTIFICATION

Create a gap analysis table:

| Coverage Type | Current Status | Recommended | Gap | Exposure ($) | Priority |
|---------------|---------------|-------------|-----|-------------|----------|

For each identified gap:
- **Exposure Amount** -- Estimated maximum loss if the uninsured event occurs
- **Probability** -- Likelihood of a claim in the next 12 months
- **Priority** -- CRITICAL / HIGH / MEDIUM / LOW based on exposure x probability
- **Est. Premium to Close Gap** -- Annual cost to obtain the recommended coverage

---

### STEP 4: COVERAGE OPTIMIZATION

Provide recommendations for:
1. **Immediate Actions** -- Coverage gaps that should be closed within 30 days
2. **Policy Bundling Opportunities** -- Where a Business Owner's Policy (BOP)
   or package policy could reduce costs
3. **Deductible Optimization** -- Where raising deductibles could reduce
   premiums without materially increasing risk
4. **Coverage Limit Adjustments** -- Where current limits may be too high
   or too low relative to actual exposure
5. **Annual Review Triggers** -- Events that should prompt a coverage review
   (new hire thresholds, revenue milestones, new locations, etc.)
6. **Total Estimated Annual Insurance Budget** -- Recommended spend as a
   percentage of revenue, benchmarked against industry norms

Format your response with clear markdown headers and tables.

---

BUSINESS CONTEXT:
{context}
"""
