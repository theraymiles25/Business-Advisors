"""PESTLE Analyzer Skill.

Performs Political, Economic, Social, Technological, Legal, and
Environmental analysis to assess external macro-environmental factors
that may impact the business.
"""

from __future__ import annotations


class PESTLEAnalyzer:
    """Conducts a full PESTLE analysis of the business's external environment.

    Evaluates macro-environmental factors across all six PESTLE dimensions,
    assessing their impact direction, magnitude, time horizon, and recommended
    strategic responses.
    """

    SKILL_NAME = "pestle_analyzer"

    PESTLE_DIMENSIONS = {
        "Political": {
            "description": (
                "Government policies, political stability, trade regulations, "
                "tax policies, labor laws, environmental regulations, and "
                "political trends that affect the business environment."
            ),
            "example_factors": [
                "Government regulatory changes",
                "Tax policy shifts (federal, state, local)",
                "Trade policies and tariffs",
                "Political stability and election cycles",
                "Government spending and subsidies",
                "Industry lobbying and advocacy",
                "Geopolitical risks affecting supply chains",
            ],
        },
        "Economic": {
            "description": (
                "Macroeconomic conditions, interest rates, inflation, exchange "
                "rates, economic growth, unemployment, consumer spending, and "
                "industry-specific economic trends."
            ),
            "example_factors": [
                "Interest rate environment and credit availability",
                "Inflation and input cost trends",
                "Economic growth / recession indicators",
                "Consumer and business spending patterns",
                "Labor market conditions and wage pressure",
                "Industry-specific economic cycles",
                "Currency exchange rate impacts",
                "Venture capital and investment climate",
            ],
        },
        "Social": {
            "description": (
                "Demographic trends, cultural shifts, consumer behavior changes, "
                "workforce expectations, health consciousness, education trends, "
                "and social attitudes relevant to the business."
            ),
            "example_factors": [
                "Demographic shifts (aging population, urbanization)",
                "Remote/hybrid work trend permanence",
                "Consumer values and buying behavior changes",
                "Workforce expectations and talent preferences",
                "Health and wellness consciousness",
                "Diversity, equity, and inclusion expectations",
                "Social media influence on brand perception",
                "Generational differences in consumption",
            ],
        },
        "Technological": {
            "description": (
                "Technology trends, innovation rates, automation, AI/ML adoption, "
                "cybersecurity landscape, digital transformation, and technology "
                "infrastructure changes."
            ),
            "example_factors": [
                "AI and automation impact on industry",
                "Cybersecurity threat landscape evolution",
                "Cloud computing and SaaS adoption trends",
                "Digital transformation pace in the industry",
                "Emerging technologies (blockchain, IoT, AR/VR)",
                "Technology obsolescence risks",
                "Data analytics and personalization capabilities",
                "Platform dependency risks (API changes, deplatforming)",
            ],
        },
        "Legal": {
            "description": (
                "Legal frameworks, regulatory compliance, litigation trends, "
                "intellectual property law, employment law, contract law, and "
                "emerging legal requirements."
            ),
            "example_factors": [
                "Data privacy regulation evolution (GDPR, CCPA successors)",
                "Employment law changes",
                "Intellectual property protection trends",
                "Litigation trends in the industry",
                "Contract enforcement and dispute resolution",
                "Accessibility requirements (ADA, WCAG)",
                "AI regulation and liability frameworks",
                "Cross-border legal complexity",
            ],
        },
        "Environmental": {
            "description": (
                "Climate change impacts, sustainability requirements, environmental "
                "regulations, carbon footprint expectations, natural disaster risks, "
                "and resource availability."
            ),
            "example_factors": [
                "Climate change physical risks (extreme weather, supply disruption)",
                "Sustainability reporting requirements",
                "Carbon footprint and ESG expectations",
                "Resource scarcity and cost volatility",
                "Green procurement and supply chain pressure",
                "Environmental regulatory compliance costs",
                "Consumer preference for sustainable businesses",
                "Energy cost and availability trends",
            ],
        },
    }

    IMPACT_RATINGS = ["Strong Positive", "Moderate Positive", "Neutral",
                      "Moderate Negative", "Strong Negative"]

    TIME_HORIZONS = ["Immediate (0-6 months)", "Near-term (6-24 months)",
                     "Medium-term (2-5 years)", "Long-term (5+ years)"]

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for conducting a PESTLE analysis.

        Args:
            context: Formatted business and financial profile text from the agent.

        Returns:
            A prompt string instructing the LLM to produce a comprehensive
            PESTLE analysis of the business's external environment.
        """
        dimension_desc = ""
        for dim, info in self.PESTLE_DIMENSIONS.items():
            examples = "\n".join(f"      - {e}" for e in info["example_factors"])
            dimension_desc += (
                f"\n### {dim[0]} -- {dim}\n"
                f"   {info['description']}\n"
                f"   Example factors to consider:\n{examples}\n"
            )

        return f"""\
Using the business information below, conduct a comprehensive **PESTLE Analysis**
to assess macro-environmental factors affecting this business.

---

## PESTLE FRAMEWORK
{dimension_desc}

---

### ANALYSIS REQUIREMENTS

For EACH of the six PESTLE dimensions:

1. **Identify 3-5 Relevant Factors** specific to this business's industry,
   location, and market position. Do not use generic factors -- tailor each
   to the business context.

2. **For Each Factor, Provide:**
   - **Factor Name** -- concise descriptive label
   - **Description** -- how this factor manifests for this specific business
   - **Impact Direction** -- Positive / Negative / Mixed
   - **Impact Magnitude** -- Strong / Moderate / Minimal
   - **Time Horizon** -- Immediate (0-6 mo) / Near-term (6-24 mo) /
     Medium-term (2-5 yr) / Long-term (5+ yr)
   - **Probability of Materialization** -- High / Medium / Low
   - **Estimated Business Impact** -- Specific, quantified where possible
     (e.g., "Could increase operating costs by 5-10% if enacted")
   - **Recommended Response** -- Proactive action the business should take

---

### OUTPUT FORMAT

For each PESTLE dimension, present factors in a table:

| Factor | Impact | Magnitude | Time Horizon | Probability | Response |
|--------|--------|-----------|-------------|-------------|----------|

After all six dimensions, provide:

**1. PESTLE Impact Summary**
- Which dimension poses the greatest threat to this business?
- Which dimension offers the greatest opportunity?
- Overall external environment assessment (Favorable / Neutral / Challenging
  / Hostile)

**2. Strategic Implications**
- Top 3 external threats requiring immediate attention
- Top 3 external opportunities to capitalize on
- Scenarios where multiple PESTLE factors compound (e.g., regulatory change
  + economic downturn)

**3. Environmental Monitoring Plan**
- Key indicators to track for each dimension
- Recommended monitoring frequency
- Trigger points that should prompt strategic review

Format your response with clear markdown headers for each PESTLE dimension.

---

BUSINESS CONTEXT:
{context}
"""
