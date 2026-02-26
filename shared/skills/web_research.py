"""Web Research Skill - Generates targeted research prompts for business analysis.

Produces structured research prompts for industry data, competitor intelligence,
market trends, regulatory information, and technology landscapes. Designed to
be used with Claude's tool-use or web-browsing capabilities.
"""

from __future__ import annotations

from typing import Optional

from models.business_profile import BusinessProfile


class WebResearchSkill:
    """Generates targeted research prompts for gathering external business intelligence.

    Provides prompt templates for different research domains: industry analysis,
    competitor research, market trends, regulatory landscape, and technology
    benchmarking. Each prompt is tailored to the specific business context.
    """

    # ------------------------------------------------------------------
    # Core prompt generation
    # ------------------------------------------------------------------

    def get_prompt(
        self,
        research_type: str,
        profile: BusinessProfile,
        focus_areas: Optional[list[str]] = None,
    ) -> str:
        """Return a research prompt tailored to the given research type and business.

        Args:
            research_type: One of 'industry', 'competitor', 'market_trends',
                'regulatory', 'technology', 'pricing', 'customer_trends'.
            profile: The business profile providing context.
            focus_areas: Optional list of specific topics to emphasize.

        Returns:
            A structured research prompt string.

        Raises:
            ValueError: If the research_type is not recognized.
        """
        generators = {
            "industry": self._industry_prompt,
            "competitor": self._competitor_prompt,
            "market_trends": self._market_trends_prompt,
            "regulatory": self._regulatory_prompt,
            "technology": self._technology_prompt,
            "pricing": self._pricing_prompt,
            "customer_trends": self._customer_trends_prompt,
        }

        generator = generators.get(research_type)
        if generator is None:
            raise ValueError(
                f"Unknown research type '{research_type}'. "
                f"Valid types: {', '.join(generators.keys())}"
            )
        return generator(profile, focus_areas)

    def get_research_types(self) -> list[str]:
        """Return all available research type keys."""
        return [
            "industry",
            "competitor",
            "market_trends",
            "regulatory",
            "technology",
            "pricing",
            "customer_trends",
        ]

    def format_context(self, profile: BusinessProfile) -> str:
        """Format the BusinessProfile into a concise research context block.

        Args:
            profile: The business profile.

        Returns:
            A context string summarizing the business for research purposes.
        """
        lines = [
            "BUSINESS CONTEXT FOR RESEARCH:",
            f"  Business: {profile.business_name}",
            f"  Industry: {profile.industry}",
        ]
        if profile.sub_industry:
            lines.append(f"  Sub-Industry: {profile.sub_industry}")
        if profile.location:
            lines.append(f"  Location: {profile.location}")
        if profile.geographic_reach:
            lines.append(f"  Geographic Reach: {profile.geographic_reach}")
        if profile.target_market:
            lines.append(f"  Target Market: {profile.target_market}")
        if profile.offerings:
            offerings_str = ", ".join(o.name for o in profile.offerings)
            lines.append(f"  Offerings: {offerings_str}")
        if profile.competitors:
            comp_str = ", ".join(c.name for c in profile.competitors)
            lines.append(f"  Known Competitors: {comp_str}")
        if profile.customer_segments:
            seg_str = ", ".join(s.name for s in profile.customer_segments)
            lines.append(f"  Customer Segments: {seg_str}")
        return "\n".join(lines)

    def get_comprehensive_prompt(self, profile: BusinessProfile) -> str:
        """Generate a single comprehensive research prompt covering all domains.

        Args:
            profile: The business profile.

        Returns:
            A detailed prompt requesting a full research sweep.
        """
        context = self.format_context(profile)
        return (
            "Conduct a comprehensive external research analysis for the following business.\n\n"
            f"{context}\n\n"
            "Cover ALL of the following research domains and provide structured findings:\n\n"
            "1. INDUSTRY OVERVIEW\n"
            "   - Industry size and growth rate\n"
            "   - Key industry trends and drivers\n"
            "   - Major industry segments\n"
            "   - Industry lifecycle stage\n\n"
            "2. COMPETITIVE LANDSCAPE\n"
            "   - Direct and indirect competitors\n"
            "   - Market share estimates\n"
            "   - Competitive positioning\n"
            "   - Competitive advantages and gaps\n\n"
            "3. MARKET TRENDS\n"
            "   - Consumer/buyer behavior shifts\n"
            "   - Emerging technologies in this space\n"
            "   - Market consolidation or fragmentation\n"
            "   - Growth opportunities\n\n"
            "4. REGULATORY ENVIRONMENT\n"
            "   - Relevant regulations and compliance requirements\n"
            "   - Upcoming regulatory changes\n"
            "   - Industry-specific licensing or certifications\n\n"
            "5. PRICING & REVENUE MODELS\n"
            "   - Common pricing models in this industry\n"
            "   - Price range benchmarks\n"
            "   - Revenue model innovations\n\n"
            "6. CUSTOMER INTELLIGENCE\n"
            "   - Customer expectations and pain points\n"
            "   - Buying process and decision factors\n"
            "   - Customer satisfaction drivers\n\n"
            "For each section, provide:\n"
            "- Key findings with specific data points where available\n"
            "- Implications for this specific business\n"
            "- Sources and confidence level (high/medium/low)\n"
            "- Recommended actions based on findings"
        )

    # ------------------------------------------------------------------
    # Research type-specific prompt generators
    # ------------------------------------------------------------------

    def _industry_prompt(
        self, profile: BusinessProfile, focus_areas: Optional[list[str]]
    ) -> str:
        context = self.format_context(profile)
        focus = self._format_focus_areas(focus_areas)

        return (
            "Research the current state of the industry for this business.\n\n"
            f"{context}\n\n"
            "Provide detailed findings on:\n"
            "1. Industry size (total market value) and growth rate\n"
            "2. Key industry trends driving change\n"
            "3. Industry lifecycle stage (introduction, growth, maturity, decline)\n"
            "4. Major sub-segments and their relative sizes\n"
            "5. Barriers to entry and exit\n"
            "6. Key success factors in this industry\n"
            "7. Industry profitability benchmarks (margins, ROIC)\n"
            "8. Technology disruption risks\n"
            "9. Supply chain dynamics\n"
            "10. Workforce trends (talent availability, skill demands)\n"
            f"{focus}\n"
            "For each finding, include the data source and your confidence level."
        )

    def _competitor_prompt(
        self, profile: BusinessProfile, focus_areas: Optional[list[str]]
    ) -> str:
        context = self.format_context(profile)
        focus = self._format_focus_areas(focus_areas)

        known_competitors = ""
        if profile.competitors:
            comp_lines = []
            for c in profile.competitors:
                line = f"  - {c.name}"
                if c.description:
                    line += f": {c.description}"
                comp_lines.append(line)
            known_competitors = (
                "\nKnown competitors (research these plus find additional ones):\n"
                + "\n".join(comp_lines)
            )

        return (
            "Conduct a detailed competitive analysis for this business.\n\n"
            f"{context}\n"
            f"{known_competitors}\n\n"
            "For each competitor (known and newly identified), research:\n"
            "1. Company overview and positioning\n"
            "2. Products/services offered and pricing\n"
            "3. Target customer segments\n"
            "4. Estimated market share or revenue\n"
            "5. Key strengths and differentiators\n"
            "6. Known weaknesses or customer complaints\n"
            "7. Recent strategic moves (funding, acquisitions, launches)\n"
            "8. Online presence and marketing approach\n"
            "9. Customer reviews and satisfaction signals\n"
            "10. Technology stack (if relevant)\n\n"
            "Also provide:\n"
            "- A competitive positioning map (describe axes and placement)\n"
            "- Gaps in the market that no competitor is addressing\n"
            "- Threats from indirect competitors or substitutes\n"
            f"{focus}"
        )

    def _market_trends_prompt(
        self, profile: BusinessProfile, focus_areas: Optional[list[str]]
    ) -> str:
        context = self.format_context(profile)
        focus = self._format_focus_areas(focus_areas)

        return (
            "Research current and emerging market trends relevant to this business.\n\n"
            f"{context}\n\n"
            "Investigate and report on:\n"
            "1. Consumer/buyer behavior shifts in this market\n"
            "2. Technology trends reshaping the industry\n"
            "3. Economic factors affecting demand\n"
            "4. Demographic or societal changes impacting the market\n"
            "5. Market growth or contraction signals\n"
            "6. Emerging business models gaining traction\n"
            "7. Investment and M&A activity in this space\n"
            "8. Geographic expansion or contraction trends\n"
            "9. Sustainability and ESG factors\n"
            "10. Predictions for the next 2-5 years\n\n"
            "For each trend:\n"
            "- Describe the trend with supporting data\n"
            "- Rate its relevance to this specific business (high/medium/low)\n"
            "- Identify opportunities and threats it creates\n"
            "- Suggest how the business should respond\n"
            f"{focus}"
        )

    def _regulatory_prompt(
        self, profile: BusinessProfile, focus_areas: Optional[list[str]]
    ) -> str:
        context = self.format_context(profile)
        focus = self._format_focus_areas(focus_areas)

        return (
            "Research the regulatory and compliance landscape for this business.\n\n"
            f"{context}\n\n"
            "Provide findings on:\n"
            "1. Federal regulations that apply to this industry\n"
            "2. State/local regulations relevant to the business location\n"
            "3. Industry-specific licensing or certification requirements\n"
            "4. Data privacy and security requirements (GDPR, CCPA, HIPAA, etc.)\n"
            "5. Employment and labor regulations\n"
            "6. Tax considerations specific to this industry\n"
            "7. Pending or proposed regulatory changes\n"
            "8. Industry self-regulation or standards bodies\n"
            "9. Insurance requirements\n"
            "10. Compliance best practices and common pitfalls\n\n"
            "For each regulation:\n"
            "- Summarize the requirement\n"
            "- Note the enforcement agency\n"
            "- Rate the compliance burden (high/medium/low)\n"
            "- Identify penalties for non-compliance\n"
            "- Recommend compliance steps\n"
            f"{focus}"
        )

    def _technology_prompt(
        self, profile: BusinessProfile, focus_areas: Optional[list[str]]
    ) -> str:
        context = self.format_context(profile)
        focus = self._format_focus_areas(focus_areas)

        tools_context = ""
        if profile.tools_and_software:
            tools_context = (
                "\nCurrent tools/software in use:\n"
                + "\n".join(f"  - {t}" for t in profile.tools_and_software)
            )

        return (
            "Research the technology landscape relevant to this business.\n\n"
            f"{context}\n"
            f"{tools_context}\n\n"
            "Provide findings on:\n"
            "1. Industry-standard technology stacks\n"
            "2. Emerging technologies relevant to this business\n"
            "3. Automation opportunities (AI, RPA, workflow)\n"
            "4. Software and tool recommendations for each function:\n"
            "   - CRM and sales\n"
            "   - Marketing and analytics\n"
            "   - Operations and project management\n"
            "   - Finance and accounting\n"
            "   - HR and team management\n"
            "5. Integration capabilities between recommended tools\n"
            "6. Technology adoption trends among competitors\n"
            "7. Build vs. buy analysis for key capabilities\n"
            "8. Cybersecurity considerations\n"
            "9. Technology cost benchmarks for businesses of this size\n"
            "10. Digital transformation priorities\n"
            f"{focus}"
        )

    def _pricing_prompt(
        self, profile: BusinessProfile, focus_areas: Optional[list[str]]
    ) -> str:
        context = self.format_context(profile)
        focus = self._format_focus_areas(focus_areas)

        offerings_context = ""
        if profile.offerings:
            off_lines = []
            for o in profile.offerings:
                line = f"  - {o.name} ({o.offering_type.value})"
                if o.pricing:
                    line += f" - Current pricing: {o.pricing}"
                off_lines.append(line)
            offerings_context = "\nCurrent offerings and pricing:\n" + "\n".join(off_lines)

        return (
            "Research pricing strategies and benchmarks for this business.\n\n"
            f"{context}\n"
            f"{offerings_context}\n\n"
            "Investigate and report on:\n"
            "1. Common pricing models in this industry\n"
            "2. Price range benchmarks for comparable services/products\n"
            "3. Competitor pricing strategies\n"
            "4. Value-based pricing opportunities\n"
            "5. Pricing psychology tactics relevant to this market\n"
            "6. Bundling or tiered pricing strategies used by competitors\n"
            "7. Discount and promotion practices in the industry\n"
            "8. Price sensitivity of target customers\n"
            "9. Pricing trends (increasing, decreasing, pressure points)\n"
            "10. Revenue model alternatives (subscription, usage-based, freemium)\n"
            f"{focus}"
        )

    def _customer_trends_prompt(
        self, profile: BusinessProfile, focus_areas: Optional[list[str]]
    ) -> str:
        context = self.format_context(profile)
        focus = self._format_focus_areas(focus_areas)

        return (
            "Research customer behavior and buying trends for this business.\n\n"
            f"{context}\n\n"
            "Investigate and report on:\n"
            "1. How target customers discover and evaluate solutions in this space\n"
            "2. Key decision-making criteria and buying factors\n"
            "3. Typical sales cycle length and stages\n"
            "4. Customer expectations for service/product quality\n"
            "5. Support and communication channel preferences\n"
            "6. Customer loyalty drivers and churn reasons\n"
            "7. Review and referral behavior patterns\n"
            "8. Content consumption preferences (how they learn about solutions)\n"
            "9. Willingness to pay and budget allocation trends\n"
            "10. Emerging customer needs not yet well-served\n"
            f"{focus}"
        )

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _format_focus_areas(self, focus_areas: Optional[list[str]]) -> str:
        """Format optional focus areas into a prompt section."""
        if not focus_areas:
            return ""
        items = "\n".join(f"  - {area}" for area in focus_areas)
        return f"\nADDITIONAL FOCUS AREAS (prioritize these):\n{items}"
