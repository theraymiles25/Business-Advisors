"""Business Intake Skill - Structured questionnaire for collecting business information.

Provides categorized question sets that systematically gather the data needed
to populate a BusinessProfile. Questions are organized by domain so agents
can request only the sections they need.
"""

from __future__ import annotations

from typing import Optional

from models.business_profile import BusinessProfile


# ---------------------------------------------------------------------------
# Question categories
# ---------------------------------------------------------------------------

QUESTION_CATEGORIES = {
    "identity": {
        "label": "Business Identity",
        "questions": [
            "What is the legal name of your business?",
            "What industry does your business operate in?",
            "Is there a specific sub-industry or niche (e.g., SaaS, e-commerce, consulting)?",
            "What is your NAICS code, if known?",
            "What is your business entity type (LLC, S-Corp, C-Corp, Sole Proprietorship, Partnership)?",
            "How many years has the business been in operation?",
            "Where is your business headquartered (city, state)?",
            "Do you operate in additional locations? If so, where?",
            "What is your website URL?",
        ],
    },
    "mission_and_vision": {
        "label": "Mission, Vision & Values",
        "questions": [
            "What is your mission statement or core purpose?",
            "What is your long-term vision for the company?",
            "What is your unique value proposition - why do customers choose you over alternatives?",
            "What core values guide your business decisions?",
        ],
    },
    "offerings": {
        "label": "Products & Services",
        "questions": [
            "List every product or service you currently offer.",
            "For each offering, describe who the target customer is.",
            "How is each product/service delivered (in-person, online, hybrid, shipped)?",
            "What is the pricing model for each offering (hourly, project, subscription, per-unit)?",
            "What is the current price or price range for each offering?",
            "Which offerings generate the most revenue?",
            "Are any offerings in decline or being considered for sunset?",
            "Are there new offerings currently in development or planned?",
        ],
    },
    "customers": {
        "label": "Customer & Market",
        "questions": [
            "Describe your ideal customer profile (demographics, firmographics, psychographics).",
            "What distinct customer segments do you serve?",
            "Approximately how many active customers/clients do you have?",
            "What is your customer retention rate or average customer lifespan?",
            "How do customers typically find you (referral, search, ads, events)?",
            "What is the primary pain point or need your customers are trying to solve?",
            "What geographic markets do you serve (local, regional, national, international)?",
            "What is your estimated total addressable market (TAM)?",
        ],
    },
    "competition": {
        "label": "Competitive Landscape",
        "questions": [
            "Who are your top 3-5 direct competitors?",
            "For each competitor, what are their key strengths?",
            "What weaknesses or gaps do your competitors have?",
            "How does your pricing compare to competitors?",
            "What differentiates you from each competitor?",
            "Are there indirect competitors or substitute solutions your customers consider?",
        ],
    },
    "team": {
        "label": "Team & Organization",
        "questions": [
            "How many full-time employees do you have?",
            "How many part-time employees or contractors do you use?",
            "What does your org structure look like (flat, hierarchical, matrix)?",
            "Who are the key people in the business and what are their roles?",
            "Are there single-point-of-failure roles (critical knowledge held by one person)?",
            "What are your biggest hiring challenges right now?",
            "Do you have documented job descriptions for every role?",
        ],
    },
    "operations": {
        "label": "Operations & Tools",
        "questions": [
            "What software tools and platforms does your business rely on?",
            "Describe your core business processes from lead to delivery.",
            "Which processes are documented as SOPs?",
            "Which processes are manual and could benefit from automation?",
            "Who are your key vendors, suppliers, or partners?",
            "What is your biggest operational bottleneck right now?",
        ],
    },
    "financials": {
        "label": "Financial Overview",
        "questions": [
            "What is your approximate annual revenue?",
            "What is your approximate monthly revenue?",
            "What is your approximate annual profit (or loss)?",
            "What is your gross margin percentage?",
            "What are your largest expense categories?",
            "What is your monthly burn rate (total monthly expenses)?",
            "How much cash reserves do you have?",
            "Do you have outstanding debt? If so, how much?",
            "What is your average deal size or average revenue per customer?",
            "What payment terms do you offer (Net 30, due on receipt, etc.)?",
        ],
    },
    "goals_and_challenges": {
        "label": "Goals & Challenges",
        "questions": [
            "What are your top 3 short-term goals (next 6-12 months)?",
            "What are your top 3 long-term goals (2-5 years)?",
            "What is the single biggest challenge facing your business right now?",
            "What have you tried in the past to address this challenge?",
            "Is there a specific revenue or growth target you are working toward?",
            "Are you considering any major changes (new market, new product, acquisition, exit)?",
        ],
    },
    "strategy": {
        "label": "Strategy & Business Model",
        "questions": [
            "Who are your key partners or strategic alliances?",
            "What are the most important activities your business performs?",
            "What key resources (people, IP, capital, technology) are essential?",
            "How do you build and maintain customer relationships?",
            "Through what channels do you reach and serve customers?",
            "Summarize your cost structure (what are you spending money on)?",
            "Summarize your revenue streams (how do you make money)?",
        ],
    },
}


class BusinessIntakeSkill:
    """Structured questionnaire skill for collecting comprehensive business information.

    Organizes intake questions into categories (identity, offerings, customers,
    financials, etc.) and provides methods to generate intake prompts, retrieve
    specific question sets, and validate profile completeness.
    """

    # ------------------------------------------------------------------
    # Prompt generation
    # ------------------------------------------------------------------

    def get_prompt(self, categories: Optional[list[str]] = None) -> str:
        """Return a prompt that instructs the LLM to conduct a business intake interview.

        Args:
            categories: Specific categories to include. If None, all categories are used.

        Returns:
            A structured prompt string for the intake interview.
        """
        selected = self._select_categories(categories)
        question_blocks = self._format_question_blocks(selected)

        return (
            "You are conducting a structured business intake interview. "
            "Your goal is to collect detailed, specific information that will be used "
            "to build a comprehensive business profile.\n\n"
            "INSTRUCTIONS:\n"
            "1. Ask questions conversationally but ensure every item is covered.\n"
            "2. Probe for specifics - avoid accepting vague answers.\n"
            "3. If the client is unsure, note it and move on rather than stalling.\n"
            "4. Summarize each section before moving to the next.\n"
            "5. At the end, provide a structured summary of all collected information.\n\n"
            "QUESTION SETS:\n\n"
            f"{question_blocks}\n\n"
            "OUTPUT FORMAT:\n"
            "After gathering all information, produce a structured summary using this format:\n\n"
            "## Business Identity\n"
            "- Business Name: ...\n"
            "- Industry: ...\n"
            "(continue for all fields)\n\n"
            "## Products & Services\n"
            "For each offering:\n"
            "- Name: ...\n"
            "- Type: service | product | hybrid\n"
            "- Description: ...\n"
            "- Target Customer: ...\n"
            "- Pricing: ...\n\n"
            "(continue for all sections)"
        )

    def format_context(self, profile: BusinessProfile) -> str:
        """Format an existing BusinessProfile into context for follow-up intake.

        Highlights fields that are missing or incomplete so the interviewer
        knows what still needs to be collected.

        Args:
            profile: The current state of the business profile.

        Returns:
            A formatted context string.
        """
        lines = ["EXISTING BUSINESS PROFILE (collected so far):"]
        lines.append(f"  Business Name: {profile.business_name}")
        lines.append(f"  Industry: {profile.industry}")

        if profile.sub_industry:
            lines.append(f"  Sub-Industry: {profile.sub_industry}")
        if profile.years_in_operation is not None:
            lines.append(f"  Years in Operation: {profile.years_in_operation}")
        if profile.team_size is not None:
            lines.append(f"  Team Size: {profile.team_size}")
        if profile.location:
            lines.append(f"  Location: {profile.location}")
        if profile.value_proposition:
            lines.append(f"  Value Proposition: {profile.value_proposition}")

        lines.append(f"\n  Offerings collected: {len(profile.offerings)}")
        lines.append(f"  Customer segments collected: {len(profile.customer_segments)}")
        lines.append(f"  Competitors collected: {len(profile.competitors)}")
        lines.append(f"  Stakeholders collected: {len(profile.stakeholders)}")
        lines.append(f"  Tools listed: {len(profile.tools_and_software)}")

        # Identify gaps
        gaps = self.get_profile_gaps(profile)
        if gaps:
            lines.append("\nMISSING / INCOMPLETE FIELDS:")
            for gap in gaps:
                lines.append(f"  - {gap}")

        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Question access helpers
    # ------------------------------------------------------------------

    def get_categories(self) -> list[str]:
        """Return all available question category keys."""
        return list(QUESTION_CATEGORIES.keys())

    def get_category_label(self, category: str) -> str:
        """Return the human-readable label for a category."""
        cat = QUESTION_CATEGORIES.get(category)
        if not cat:
            raise ValueError(f"Unknown category: {category}")
        return cat["label"]

    def get_questions(self, category: str) -> list[str]:
        """Return the list of questions for a specific category.

        Args:
            category: One of the keys in QUESTION_CATEGORIES.

        Returns:
            List of question strings.

        Raises:
            ValueError: If the category does not exist.
        """
        cat = QUESTION_CATEGORIES.get(category)
        if not cat:
            raise ValueError(
                f"Unknown category '{category}'. "
                f"Valid categories: {', '.join(QUESTION_CATEGORIES.keys())}"
            )
        return cat["questions"]

    def get_all_questions_flat(self) -> list[dict[str, str]]:
        """Return every question with its category as a flat list of dicts.

        Returns:
            List of dicts with keys 'category', 'label', and 'question'.
        """
        result = []
        for key, cat in QUESTION_CATEGORIES.items():
            for q in cat["questions"]:
                result.append(
                    {"category": key, "label": cat["label"], "question": q}
                )
        return result

    def get_total_question_count(self) -> int:
        """Return the total number of intake questions across all categories."""
        return sum(len(c["questions"]) for c in QUESTION_CATEGORIES.values())

    # ------------------------------------------------------------------
    # Completeness checking
    # ------------------------------------------------------------------

    def get_profile_gaps(self, profile: BusinessProfile) -> list[str]:
        """Identify fields in the BusinessProfile that are missing or empty.

        Returns:
            List of human-readable gap descriptions.
        """
        gaps: list[str] = []

        if not profile.business_name:
            gaps.append("Business name is missing")
        if not profile.industry:
            gaps.append("Industry is missing")
        if not profile.sub_industry:
            gaps.append("Sub-industry is not specified")
        if not profile.business_type:
            gaps.append("Business entity type is not specified")
        if profile.years_in_operation is None:
            gaps.append("Years in operation is unknown")
        if not profile.location:
            gaps.append("Location is missing")
        if not profile.website:
            gaps.append("Website URL is missing")
        if not profile.mission_statement:
            gaps.append("Mission statement is missing")
        if not profile.value_proposition:
            gaps.append("Value proposition is not defined")
        if not profile.offerings:
            gaps.append("No products or services have been listed")
        if profile.team_size is None:
            gaps.append("Team size is unknown")
        if not profile.stakeholders:
            gaps.append("No stakeholders/key people have been identified")
        if not profile.customer_segments:
            gaps.append("No customer segments have been defined")
        if not profile.ideal_customer_profile:
            gaps.append("Ideal customer profile is missing")
        if profile.total_active_customers is None:
            gaps.append("Total active customer count is unknown")
        if not profile.target_market:
            gaps.append("Target market is not specified")
        if not profile.competitors:
            gaps.append("No competitors have been identified")
        if not profile.tools_and_software:
            gaps.append("No tools or software have been listed")
        if not profile.key_processes:
            gaps.append("Key processes have not been documented")
        if not profile.current_challenges:
            gaps.append("Current challenges have not been identified")
        if not profile.goals_short_term:
            gaps.append("Short-term goals are missing")
        if not profile.goals_long_term:
            gaps.append("Long-term goals are missing")

        return gaps

    def get_completeness_score(self, profile: BusinessProfile) -> float:
        """Return a 0.0 - 1.0 score indicating how complete the profile is.

        Calculated as the ratio of filled fields to total expected fields.
        """
        total_fields = 23  # matches the number of checks in get_profile_gaps
        gaps = len(self.get_profile_gaps(profile))
        filled = total_fields - gaps
        return round(filled / total_fields, 2)

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _select_categories(
        self, categories: Optional[list[str]]
    ) -> dict[str, dict]:
        """Select and validate category keys."""
        if categories is None:
            return QUESTION_CATEGORIES

        selected = {}
        for key in categories:
            if key not in QUESTION_CATEGORIES:
                raise ValueError(
                    f"Unknown category '{key}'. "
                    f"Valid categories: {', '.join(QUESTION_CATEGORIES.keys())}"
                )
            selected[key] = QUESTION_CATEGORIES[key]
        return selected

    def _format_question_blocks(self, categories: dict[str, dict]) -> str:
        """Format question categories into numbered blocks."""
        blocks: list[str] = []
        for i, (key, cat) in enumerate(categories.items(), 1):
            header = f"{i}. {cat['label']}"
            questions = "\n".join(
                f"   {chr(96 + j)}. {q}" for j, q in enumerate(cat["questions"], 1)
            )
            blocks.append(f"{header}\n{questions}")
        return "\n\n".join(blocks)
