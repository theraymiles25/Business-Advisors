"""Industry Classifier Skill.

Identifies the business's industry, sub-industry, and standard
classification codes (NAICS, SIC) to enable benchmark lookups
and peer-group comparisons.
"""

from __future__ import annotations


class IndustryClassifier:
    """Classifies the business by industry, sub-industry, and standard codes."""

    SKILL_NAME = "industry_classifier"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for industry classification.

        Args:
            context: Formatted business profile text from the agent.

        Returns:
            A prompt string instructing the LLM to classify the business
            and provide relevant benchmark context.
        """
        return f"""\
Analyze the following business information and produce a comprehensive
**Industry Classification** report.

---

### PRIMARY CLASSIFICATION

1. **Industry** -- The broadest sector (e.g., "Information Technology",
   "Professional Services", "Healthcare").
2. **Sub-Industry** -- A more specific vertical within the industry
   (e.g., "Custom Software Development", "Management Consulting",
   "Telehealth Platforms").
3. **NAICS Code** -- The most applicable 6-digit North American Industry
   Classification System code. Provide the code, its official title,
   and a brief explanation of why it fits.
4. **SIC Code** -- The most applicable 4-digit Standard Industrial
   Classification code. Provide the code, its official title, and a
   brief explanation of why it fits.

If the business spans multiple classifications, list up to three NAICS
and SIC codes in order of relevance.

---

### SECONDARY CLASSIFICATION

5. **Business Model Type** -- B2B, B2C, B2B2C, B2G, D2C, Marketplace,
   Platform, or a combination.
6. **Company Stage** -- Startup / Early Stage / Growth / Established /
   Mature / Turnaround.
7. **Company Size Category** -- Micro (<10 employees), Small (10-49),
   Medium (50-249), Large (250+). Base on available information.

---

### BENCHMARK CONTEXT

8. **Peer Group** -- Describe the peer group this business should be
   benchmarked against. Include:
   - Industry vertical.
   - Revenue range (if inferable).
   - Geographic scope.
   - Typical competitors in this peer group.

9. **Key Industry Metrics** -- List 5-8 metrics commonly used to
   benchmark performance in this specific industry/sub-industry
   (e.g., revenue per employee, customer acquisition cost, churn rate,
   utilization rate). Provide typical ranges where known.

10. **Industry Trends** -- Identify 3-5 macro trends affecting this
    industry that the business should be aware of. For each, note
    whether it represents a headwind or tailwind.

11. **Regulatory Landscape** -- Note any significant regulations,
    licensing requirements, or compliance obligations common to this
    industry classification.

Format your response with clear markdown headers.

---

BUSINESS CONTEXT:
{context}
"""
