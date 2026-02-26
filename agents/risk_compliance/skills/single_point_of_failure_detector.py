"""Single Point of Failure Detector Skill.

Identifies where the business critically depends on a single person,
client, vendor, system, or process, and recommends redundancy strategies
to eliminate or mitigate these concentration risks.
"""

from __future__ import annotations


class SinglePointOfFailureDetector:
    """Detects single points of failure across all dimensions of the business.

    Analyzes people dependencies, client concentration, vendor reliance,
    technology dependencies, process bottlenecks, and knowledge silos to
    identify where a single failure could cause disproportionate damage.
    """

    SKILL_NAME = "single_point_of_failure_detector"

    # Dimensions to scan for single points of failure
    SPOF_DIMENSIONS = {
        "People": (
            "Key person dependencies -- individuals whose absence (departure, "
            "illness, or unavailability) would critically impair operations, "
            "revenue generation, or client relationships."
        ),
        "Clients": (
            "Revenue concentration in one or few clients -- where the loss of "
            "a single client would cause significant financial distress."
        ),
        "Vendors / Suppliers": (
            "Critical vendor dependencies -- suppliers, platforms, or service "
            "providers with no viable alternative that the business relies on "
            "for daily operations or delivery."
        ),
        "Technology / Systems": (
            "System dependencies -- software, platforms, infrastructure, or "
            "tools where a failure or discontinuation would halt business "
            "operations with no immediate workaround."
        ),
        "Processes": (
            "Process bottlenecks -- workflows or procedures that funnel through "
            "a single step, approval, or resource, creating a chokepoint."
        ),
        "Knowledge / IP": (
            "Undocumented knowledge -- critical institutional knowledge, "
            "procedures, passwords, configurations, or client relationships "
            "that exist only in one person's head."
        ),
        "Financial": (
            "Revenue stream concentration -- dependency on a single product, "
            "service, channel, or market for the majority of revenue."
        ),
        "Geographic / Physical": (
            "Location dependencies -- reliance on a single physical location, "
            "data center, or geographic market."
        ),
    }

    SEVERITY_LEVELS = {
        "CRITICAL": "Business would likely cease operations within days/weeks",
        "HIGH": "Major revenue loss or operational disruption for weeks/months",
        "MEDIUM": "Significant inconvenience and cost, but recoverable in days",
        "LOW": "Minor disruption, workarounds readily available",
    }

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for detecting single points of failure.

        Args:
            context: Formatted business and financial profile text from the agent.

        Returns:
            A prompt string instructing the LLM to identify and analyze all
            single points of failure in the business.
        """
        dimension_desc = ""
        for dim, desc in self.SPOF_DIMENSIONS.items():
            dimension_desc += f"\n**{dim}:** {desc}\n"

        severity_desc = "\n".join(
            f"   - **{level}:** {desc}" for level, desc in self.SEVERITY_LEVELS.items()
        )

        return f"""\
Using the business and financial information below, perform a thorough
**Single Point of Failure (SPOF) Analysis** to identify where the business
is dangerously dependent on single resources, relationships, or systems.

---

### DIMENSIONS TO ANALYZE

Scan for single points of failure across each of these dimensions:
{dimension_desc}

---

### ANALYSIS FORMAT

For EACH identified single point of failure, provide:

1. **SPOF ID** (e.g., PPL-1 for first people dependency, CLI-1 for first
   client dependency, VEN-1 for vendor, etc.)
2. **Dimension** -- Which dimension category it falls under
3. **Description** -- What the dependency is and why it is a single point
4. **What Breaks** -- Specific consequences if this single point fails:
   - Immediate impact (first 24-48 hours)
   - Short-term impact (first 1-4 weeks)
   - Long-term impact (if unresolved)
5. **Revenue / Operational Impact** -- Quantified estimate:
   - Dollar amount of revenue at risk
   - Percentage of operations affected
   - Number of clients/stakeholders impacted
6. **Current Mitigation** -- Any existing backup, redundancy, or workaround
   (even if partial)
7. **Severity Rating:**
{severity_desc}
8. **Probability of Occurrence** -- Estimated likelihood within next 12 months
   (Low < 10%, Medium 10-30%, High 30-60%, Very High > 60%)

---

### OUTPUT REQUIREMENTS

**SPOF Register Table:**

| ID | Dimension | Description | Severity | Impact ($) | Probability | Urgency |
|----|-----------|-------------|----------|-----------|-------------|---------|

Sort by Urgency (Severity x Probability), highest first.

**Redundancy Recommendations:**

For EACH identified SPOF, provide a specific redundancy or mitigation strategy:

1. **Quick Fix (0-30 days):** Immediate step to reduce exposure
   - Estimated cost and effort
2. **Structural Fix (1-6 months):** Systematic change to eliminate the SPOF
   - Estimated cost and effort
3. **Prevention Measure:** Ongoing practice to prevent re-emergence

**Concentration Risk Dashboard:**

Summarize the overall concentration risk profile:
- Total number of SPOFs by dimension
- Aggregate revenue at risk from all SPOFs
- Most critical SPOF requiring immediate attention
- Overall business resilience rating (1-10)

**Cross-Training and Documentation Plan:**

For people and knowledge SPOFs specifically, outline:
- Priority cross-training pairs (who should learn what from whom)
- Documentation requirements (SOPs, runbooks, access credentials)
- Timeline and milestones for knowledge transfer

Format your response with clear markdown headers for each section.

---

BUSINESS CONTEXT:
{context}
"""
