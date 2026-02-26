"""Risk Matrix Builder Skill.

Creates probability x impact risk matrices with color-coded severity
classifications, enabling visual prioritization of business risks.
"""

from __future__ import annotations


class RiskMatrixBuilder:
    """Builds a comprehensive probability x impact risk matrix for the business.

    Scores each identified risk on two dimensions (probability and impact),
    calculates composite risk scores, and classifies severity into color-coded
    tiers: LOW (green), MEDIUM (yellow), HIGH (orange), CRITICAL (red).
    """

    SKILL_NAME = "risk_matrix_builder"

    # Severity thresholds based on probability (1-5) x impact (1-5) = 1-25
    SEVERITY_BANDS = {
        "CRITICAL": (16, 25),  # Red
        "HIGH": (10, 15),      # Orange
        "MEDIUM": (5, 9),      # Yellow
        "LOW": (1, 4),         # Green
    }

    PROBABILITY_SCALE = {
        1: "Rare (< 5%)",
        2: "Unlikely (5-20%)",
        3: "Possible (20-50%)",
        4: "Likely (50-80%)",
        5: "Almost Certain (> 80%)",
    }

    IMPACT_SCALE = {
        1: "Negligible (< 1% of revenue)",
        2: "Minor (1-5% of revenue)",
        3: "Moderate (5-15% of revenue)",
        4: "Major (15-30% of revenue)",
        5: "Catastrophic (> 30% of revenue or existential)",
    }

    RISK_CATEGORIES = [
        "Operational",
        "Financial",
        "Strategic",
        "Legal/Regulatory",
        "Reputational",
        "Technological",
        "Human Capital",
    ]

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for building a probability x impact risk matrix.

        Args:
            context: Formatted business and financial profile text from the agent.

        Returns:
            A prompt string instructing the LLM to produce a complete risk matrix
            with color-coded severity classifications.
        """
        probability_desc = "\n".join(
            f"   {k}: {v}" for k, v in self.PROBABILITY_SCALE.items()
        )
        impact_desc = "\n".join(
            f"   {k}: {v}" for k, v in self.IMPACT_SCALE.items()
        )
        category_list = "\n".join(f"   - {c}" for c in self.RISK_CATEGORIES)

        return f"""\
Using the business and financial information below, construct a comprehensive
**Risk Matrix** that maps every material business risk on a probability x impact
grid.

---

### RISK IDENTIFICATION

Identify ALL material risks across these categories:
{category_list}

For each risk, provide:
- **Risk ID** (e.g., OP-1 for first operational risk, FIN-2 for second financial)
- **Risk Name** -- concise label
- **Category** -- one of the categories above
- **Description** -- what could go wrong and how it manifests
- **Root Cause(s)** -- underlying factors that make this risk possible
- **Affected Areas** -- which business functions or stakeholders are impacted

---

### RISK SCORING

Score every identified risk on two axes:

**Probability Scale (1-5):**
{probability_desc}

**Impact Scale (1-5):**
{impact_desc}

For each risk, provide:
1. **Probability Score** (1-5) with brief justification
2. **Impact Score** (1-5) with brief justification
3. **Risk Score** = Probability x Impact
4. **Severity Classification:**
   - CRITICAL (16-25) -- Immediate action required; existential threat
   - HIGH (10-15) -- Urgent mitigation needed within 30 days
   - MEDIUM (5-9) -- Planned mitigation within 90 days
   - LOW (1-4) -- Monitor and accept or mitigate opportunistically
5. **Estimated Financial Exposure** -- dollar estimate of potential loss

---

### OUTPUT FORMAT

Present the risk matrix as a **Markdown table** sorted by Risk Score (highest
first) with these columns:

| Risk ID | Risk Name | Category | Probability | Impact | Score | Severity | Est. Exposure |

After the table, provide:

1. **Risk Heat Map Summary** -- Count of risks by severity tier
2. **Top 5 Risks Deep Dive** -- For each of the five highest-scored risks,
   provide a paragraph explaining the full risk scenario, cascading effects,
   and preliminary mitigation ideas
3. **Risk Correlation Analysis** -- Identify risks that are interconnected
   (where one risk materializing increases the probability of another)
4. **Risk Velocity Assessment** -- For the top risks, estimate how quickly
   each could escalate from trigger event to full impact (hours, days, weeks,
   months)

Format your response with clear markdown headers for each section.

---

BUSINESS CONTEXT:
{context}
"""
