"""Data Privacy Auditor Skill.

Assesses compliance with GDPR, CCPA/CPRA, state privacy laws, and
other data protection regulations, identifying gaps in data handling
practices and recommending remediation steps.
"""

from __future__ import annotations


class DataPrivacyAuditor:
    """Audits the business's data privacy posture against applicable regulations.

    Evaluates data collection, processing, storage, and sharing practices
    against GDPR, CCPA/CPRA, state privacy laws, and industry-specific
    data protection requirements.
    """

    SKILL_NAME = "data_privacy_auditor"

    # Key privacy regulations with their core requirements
    PRIVACY_REGULATIONS = {
        "GDPR": {
            "jurisdiction": "EU/EEA (and businesses processing EU resident data)",
            "key_requirements": [
                "Lawful basis for processing personal data",
                "Data subject rights (access, rectification, erasure, portability)",
                "Privacy by design and by default",
                "Data Protection Impact Assessments (DPIAs)",
                "Data breach notification within 72 hours",
                "Data Processing Agreements (DPAs) with processors",
                "Records of processing activities (ROPA)",
                "Data Protection Officer (DPO) appointment (if required)",
                "Cross-border transfer mechanisms (SCCs, adequacy decisions)",
                "Cookie consent and tracking compliance",
            ],
            "max_penalty": "4% of annual global turnover or EUR 20M (whichever greater)",
        },
        "CCPA/CPRA": {
            "jurisdiction": "California (businesses meeting revenue/data thresholds)",
            "key_requirements": [
                "Right to know what personal information is collected",
                "Right to delete personal information",
                "Right to opt-out of sale/sharing of personal information",
                "Right to correct inaccurate personal information",
                "Right to limit use of sensitive personal information",
                "Privacy policy with required disclosures",
                "Do Not Sell/Share link on website",
                "Reasonable security measures",
                "Data minimization and purpose limitation",
                "Service provider and contractor agreements",
            ],
            "max_penalty": "$7,500 per intentional violation; private right of action for breaches",
        },
        "State Privacy Laws": {
            "jurisdiction": "Virginia (VCDPA), Colorado (CPA), Connecticut (CTDPA), "
                          "Utah (UCPA), Texas (TDPSA), Oregon (OCPA), Montana (MCDPA), "
                          "and growing list of states",
            "key_requirements": [
                "Consumer rights (access, delete, correct, portability)",
                "Opt-out rights for targeted advertising and profiling",
                "Data protection assessments for high-risk processing",
                "Universal opt-out mechanism recognition",
                "Privacy notice requirements",
                "Processor agreement requirements",
            ],
            "max_penalty": "Varies by state; typically $7,500-$20,000 per violation",
        },
        "COPPA": {
            "jurisdiction": "United States (websites/apps collecting data from children under 13)",
            "key_requirements": [
                "Verifiable parental consent before collecting children's data",
                "Clear privacy policy describing data practices",
                "Parental access and deletion rights",
                "Data minimization for children's information",
                "Reasonable data security measures",
            ],
            "max_penalty": "$50,120 per violation (adjusted for inflation)",
        },
    }

    # Data privacy audit domains
    AUDIT_DOMAINS = [
        "Data Collection & Consent",
        "Data Storage & Security",
        "Data Processing & Use",
        "Data Sharing & Third Parties",
        "Data Subject/Consumer Rights",
        "Data Retention & Deletion",
        "Cross-Border Data Transfers",
        "Incident Response & Breach Notification",
        "Privacy Governance & Documentation",
        "Website & Digital Privacy Compliance",
    ]

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for auditing data privacy compliance.

        Args:
            context: Formatted business and financial profile text from the agent.

        Returns:
            A prompt string instructing the LLM to produce a comprehensive
            data privacy audit assessing compliance with applicable regulations.
        """
        regulation_desc = ""
        for reg, info in self.PRIVACY_REGULATIONS.items():
            reqs = "\n".join(f"      - {r}" for r in info["key_requirements"])
            regulation_desc += (
                f"\n**{reg}:**\n"
                f"   Jurisdiction: {info['jurisdiction']}\n"
                f"   Max Penalty: {info['max_penalty']}\n"
                f"   Key Requirements:\n{reqs}\n"
            )

        audit_list = "\n".join(f"   {i+1}. {d}" for i, d in enumerate(self.AUDIT_DOMAINS))

        return f"""\
Using the business information below, perform a comprehensive **Data Privacy
Audit** to assess the business's compliance posture with applicable data
privacy regulations.

---

### APPLICABLE REGULATIONS
{regulation_desc}

---

### STEP 1: APPLICABILITY ASSESSMENT

Determine which privacy regulations apply to this business based on:
- Geographic location and customer base
- Revenue thresholds
- Volume of personal data processed
- Types of data collected (sensitive, children's, health, financial)
- Whether data is sold or shared with third parties
- Industry-specific requirements

---

### STEP 2: DATA MAPPING ASSESSMENT

Evaluate the business's likely data practices across:
{audit_list}

For each audit domain, assess:
- **Current Likely Practice** -- Based on business type and industry norms
- **Compliance Status** -- Compliant / Partially Compliant / Non-Compliant / Unknown
- **Gaps Identified** -- Specific deficiencies
- **Risk Level** -- CRITICAL / HIGH / MEDIUM / LOW
- **Remediation Steps** -- Specific actions to address gaps

---

### STEP 3: PRIVACY PROGRAM MATURITY ASSESSMENT

Rate the likely maturity of the business's privacy program on a 1-5 scale:

1. **Ad Hoc** -- No formal privacy practices
2. **Developing** -- Some awareness, inconsistent practices
3. **Defined** -- Documented policies, basic compliance in place
4. **Managed** -- Comprehensive program with monitoring and training
5. **Optimized** -- Privacy embedded in culture, continuous improvement

Assess maturity across:
- Privacy governance and leadership
- Policy and procedure documentation
- Technical controls and security measures
- Employee training and awareness
- Vendor management and due diligence
- Incident response preparedness
- Consumer/data subject request handling

---

### STEP 4: PRIVACY AUDIT FINDINGS TABLE

| Domain | Regulation | Status | Risk Level | Gap | Remediation | Cost Est. |
|--------|-----------|--------|-----------|-----|-------------|----------|

---

### STEP 5: PRIVACY ROADMAP

Provide a phased remediation plan:

**Phase 1: Critical Compliance (0-30 days)**
- Actions to address immediate legal exposure

**Phase 2: Foundation Building (1-3 months)**
- Core policies, procedures, and technical controls

**Phase 3: Program Maturity (3-6 months)**
- Training, monitoring, and vendor compliance

**Phase 4: Continuous Improvement (6-12 months)**
- Audit cycles, refinement, and advanced capabilities

Include estimated budget for each phase.

Format your response with clear markdown headers and tables.

---

BUSINESS CONTEXT:
{context}
"""
