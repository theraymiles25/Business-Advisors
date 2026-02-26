"""Compliance Checker Skill.

Checks the business against industry-specific regulatory frameworks
including GDPR, HIPAA, PCI-DSS, SOX, OSHA, ADA, FTC, state privacy
laws, and sector-specific regulations.
"""

from __future__ import annotations


class ComplianceChecker:
    """Evaluates business compliance posture against applicable regulations.

    Identifies which regulations apply based on industry, location, size,
    and data handling practices, then assesses compliance status and gaps.
    """

    SKILL_NAME = "compliance_checker"

    # Major regulatory frameworks organized by domain
    REGULATORY_FRAMEWORKS = {
        "Data Privacy": [
            "GDPR (EU General Data Protection Regulation)",
            "CCPA/CPRA (California Consumer Privacy Act / Rights Act)",
            "State Privacy Laws (Virginia VCDPA, Colorado CPA, Connecticut CTDPA, etc.)",
            "COPPA (Children's Online Privacy Protection Act)",
            "FERPA (Family Educational Rights and Privacy Act)",
        ],
        "Healthcare": [
            "HIPAA (Health Insurance Portability and Accountability Act)",
            "HITECH Act",
            "FDA Regulations (if applicable)",
        ],
        "Financial": [
            "SOX (Sarbanes-Oxley Act)",
            "PCI-DSS (Payment Card Industry Data Security Standard)",
            "GLBA (Gramm-Leach-Bliley Act)",
            "BSA/AML (Bank Secrecy Act / Anti-Money Laundering)",
            "FINRA Regulations",
        ],
        "Workplace": [
            "OSHA (Occupational Safety and Health Administration)",
            "ADA (Americans with Disabilities Act)",
            "EEOC (Equal Employment Opportunity Commission)",
            "FMLA (Family and Medical Leave Act)",
            "FLSA (Fair Labor Standards Act)",
            "WARN Act (Worker Adjustment and Retraining Notification)",
        ],
        "Consumer Protection": [
            "FTC Act (Federal Trade Commission Act)",
            "CAN-SPAM Act",
            "TCPA (Telephone Consumer Protection Act)",
            "ADA Web Accessibility (WCAG compliance)",
        ],
        "Industry-Specific": [
            "SOC 2 (Service Organization Control)",
            "ISO 27001 (Information Security Management)",
            "NIST Cybersecurity Framework",
            "Export Controls (ITAR/EAR)",
        ],
    }

    COMPLIANCE_STATUSES = [
        "Compliant",
        "Partially Compliant",
        "Non-Compliant",
        "Unknown / Not Assessed",
        "Not Applicable",
    ]

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for checking regulatory compliance.

        Args:
            context: Formatted business and financial profile text from the agent.

        Returns:
            A prompt string instructing the LLM to produce a comprehensive
            compliance assessment against applicable regulations.
        """
        framework_list = ""
        for domain, regulations in self.REGULATORY_FRAMEWORKS.items():
            framework_list += f"\n**{domain}:**\n"
            for reg in regulations:
                framework_list += f"   - {reg}\n"

        status_list = "\n".join(f"   - {s}" for s in self.COMPLIANCE_STATUSES)

        return f"""\
Using the business information below, perform a comprehensive **Regulatory
Compliance Assessment**. Determine which regulations apply to this business
and evaluate its likely compliance posture.

---

### STEP 1: APPLICABILITY DETERMINATION

Review the following regulatory frameworks and determine which apply to this
business based on its industry, location, size, data handling, customer base,
and business model:
{framework_list}

For EACH framework, state:
- **Applies:** Yes / No / Potentially
- **Rationale:** Brief explanation of why it applies or does not
- **Triggered By:** What specific business activity or characteristic triggers
  applicability (e.g., "Processes personal data of EU residents",
  "Handles payment card data")

---

### STEP 2: COMPLIANCE ASSESSMENT

For each APPLICABLE regulation, provide a detailed assessment:

1. **Regulation Name and Citation**
2. **Compliance Status:**
{status_list}
3. **Key Requirements** -- List the 5-10 most important requirements
4. **Identified Gaps** -- Specific areas where the business likely falls short
5. **Risk of Non-Compliance** -- Potential penalties, fines, and business impact
   (quantify where possible: e.g., "GDPR fines up to 4% of annual revenue or
   20M EUR, whichever is greater")
6. **Remediation Steps** -- Ordered list of actions to achieve/maintain compliance
7. **Estimated Remediation Cost** -- Rough cost estimate for achieving compliance
8. **Timeline to Compliance** -- Realistic timeline for full compliance

---

### STEP 3: COMPLIANCE PRIORITY MATRIX

Create a priority matrix for compliance remediation:

| Regulation | Status | Penalty Risk | Remediation Cost | Priority |
|------------|--------|-------------|-----------------|----------|

Sort by priority (considering penalty severity, likelihood of enforcement,
and remediation difficulty).

---

### STEP 4: COMPLIANCE PROGRAM RECOMMENDATIONS

Provide overarching recommendations for building a sustainable compliance
program:

1. **Governance Structure** -- Who should own compliance and how
2. **Documentation Needs** -- Policies, procedures, and records required
3. **Training Requirements** -- Staff training programs needed
4. **Monitoring & Audit** -- Ongoing compliance monitoring approach
5. **Vendor/Third-Party Compliance** -- How to ensure supply chain compliance
6. **Budget Estimate** -- Annual compliance program operating cost

Format your response with clear markdown headers and tables.

---

BUSINESS CONTEXT:
{context}
"""
