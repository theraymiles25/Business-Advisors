"""Market Gap Finder Skill.

Identifies underserved niches, unmet customer needs, and white-space
opportunities that the client can exploit based on the competitive
landscape analysis.
"""

from __future__ import annotations


class MarketGapFinder:
    """Discovers market gaps and unmet needs across the competitive set.

    Analyses customer segments competitors overlook, capability gaps no
    player adequately addresses, geographic or demographic white space,
    and emerging needs not yet served.  Output uses ``## SECTION_NAME``
    markers for downstream parsing.
    """

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for market-gap identification.

        Parameters
        ----------
        context:
            Pre-formatted string containing the business profile, financial
            profile, competitor profiles, feature matrices, and prior-agent
            findings relevant to gap analysis.

        Returns
        -------
        str
            The complete prompt to send to the LLM.
        """
        return (
            "You are a market strategist specializing in identifying "
            "underserved segments, unmet needs, and white-space "
            "opportunities.\n\n"
            "Using the context below, conduct a thorough market-gap "
            "analysis for this business.\n\n"
            f"{context}\n\n"
            "Produce the following sections:\n\n"
            "## UNDERSERVED_SEGMENTS\n"
            "Identify customer segments that existing competitors "
            "under-serve or ignore entirely. For each segment:\n"
            "- Segment name and description\n"
            "- Why competitors overlook it (too small, too complex, "
            "misaligned with their model, etc.)\n"
            "- Estimated size or revenue potential (directional)\n"
            "- How the client could serve this segment\n"
            "- Fit with the client's existing capabilities (high / "
            "moderate / low)\n\n"
            "## CAPABILITY_GAPS\n"
            "List capabilities, features, or service attributes that no "
            "competitor (including the client) addresses well:\n"
            "- Gap description\n"
            "- Customer pain point it maps to\n"
            "- Potential solutions or approaches\n"
            "- First-mover advantage potential (high / moderate / low)\n\n"
            "## GEOGRAPHIC_DEMOGRAPHIC_WHITE_SPACE\n"
            "Identify geographic regions, demographics, or verticals where "
            "competitive coverage is thin:\n"
            "- White-space description\n"
            "- Why it is under-penetrated\n"
            "- Market-entry considerations for the client\n"
            "- Revenue potential estimate (directional)\n\n"
            "## EMERGING_NEEDS\n"
            "Describe emerging customer needs driven by technology shifts, "
            "regulatory changes, cultural trends, or economic conditions "
            "that no current competitor adequately satisfies:\n"
            "- Need description and driver\n"
            "- Timeline (emerging now, 1-2 years, 3+ years)\n"
            "- How the client could position early\n"
            "- Risk if the client ignores this trend\n\n"
            "## ADJACENT_OPPORTUNITIES\n"
            "Suggest adjacent markets, complementary services, or "
            "partnership-driven expansions the client could pursue to "
            "capture value that competitors leave on the table:\n"
            "- Opportunity description\n"
            "- Strategic rationale\n"
            "- Required investment level (low / moderate / high)\n"
            "- Expected time to revenue\n\n"
            "## GAP_PRIORITISATION\n"
            "Rank the top 5 gaps or opportunities by a combination of "
            "market attractiveness and client fit. For each, provide:\n"
            "- Rank and name\n"
            "- Attractiveness score (1-5)\n"
            "- Client fit score (1-5)\n"
            "- Combined priority: CRITICAL / HIGH / MEDIUM / LOW\n"
            "- Recommended first step\n\n"
            "## MARKET_GAP_SUMMARY\n"
            "A concise paragraph summarising the most compelling market "
            "gaps, the single highest-priority opportunity, and the "
            "recommended next action."
        )
