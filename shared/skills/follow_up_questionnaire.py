"""Follow-Up Questionnaire Skill - Domain-specific follow-up questions.

Provides specialized follow-up question sets that each agent can use
beyond the initial intake. Questions are organized by agent domain and
can be customized based on findings from the initial analysis.
"""

from __future__ import annotations

from typing import Optional

from models.agent_report import AgentReport
from models.business_profile import BusinessProfile
from models.financial_profile import FinancialProfile


# ---------------------------------------------------------------------------
# Agent-specific follow-up question sets
# ---------------------------------------------------------------------------

FOLLOW_UP_QUESTIONS = {
    "business_overview": {
        "label": "Business Overview Follow-Up",
        "description": "Deep-dive questions for understanding the business model and strategy",
        "questions": [
            "What is your primary competitive advantage and how sustainable is it?",
            "If you could change one thing about your business model, what would it be?",
            "What percentage of your revenue is recurring vs. one-time?",
            "How has your business model evolved since you started?",
            "What is the biggest misconception customers have about your business?",
            "Which offering has the highest profit margin and which has the lowest?",
            "Are there any offerings you provide because of client demand but wish you could stop?",
            "What does your ideal state look like in 3 years?",
        ],
    },
    "financial_health": {
        "label": "Financial Deep-Dive",
        "description": "Detailed financial questions beyond the initial intake",
        "questions": [
            "What are your payment collection terms and what is your average days-to-collect?",
            "Do you have any seasonal revenue patterns? If so, describe them.",
            "What is your largest single expense category and has it been growing?",
            "Have you taken on any debt or lines of credit? What are the terms?",
            "What financial software or tools do you use for accounting and invoicing?",
            "Do you have a formal budget or financial plan for this year?",
            "What is your policy on discounts and write-offs?",
            "Are there any outstanding accounts receivable over 90 days?",
            "What is your tax situation - any credits, deferrals, or issues?",
            "Do you have business insurance? What types and coverage levels?",
        ],
    },
    "customer_intelligence": {
        "label": "Customer Intelligence Follow-Up",
        "description": "Questions to deepen understanding of customer dynamics",
        "questions": [
            "Walk me through a typical customer journey from first contact to ongoing service.",
            "What is your current customer feedback collection process?",
            "What are the top 3 complaints you hear from customers?",
            "Why do customers leave (top 3 reasons for churn)?",
            "How do your best customers differ from your average customers?",
            "What is your referral process and what percentage of new business comes from referrals?",
            "Do you have case studies or testimonials from satisfied customers?",
            "How do you segment your customer communications?",
            "What upsell or cross-sell opportunities exist with current customers?",
            "Is there a customer advisory board or regular feedback loop?",
        ],
    },
    "competitive_analysis": {
        "label": "Competitive Analysis Follow-Up",
        "description": "Questions about competitive positioning and market dynamics",
        "questions": [
            "Have you lost any deals to competitors recently? If so, which ones and why?",
            "What do your competitors do better than you?",
            "What do you do that your competitors cannot or do not do?",
            "Are any new competitors emerging in your space?",
            "How do customers typically evaluate you against competitors?",
            "Do you track competitor pricing, features, or marketing?",
            "Have any competitors been acquired or merged recently?",
            "Is there a competitor whose business model you admire? Why?",
        ],
    },
    "talent_team": {
        "label": "Team & Talent Follow-Up",
        "description": "Questions about team structure, culture, and talent management",
        "questions": [
            "Describe your company culture in 3 words.",
            "What is your biggest hiring challenge right now?",
            "Are there any roles that have been open for more than 3 months?",
            "How do you handle performance reviews and feedback?",
            "What training or professional development do you offer?",
            "Is there anyone on the team who is a single point of failure?",
            "How do you handle knowledge transfer when someone leaves?",
            "What is your compensation philosophy (market rate, above, below)?",
            "Do you use contractors or freelancers? For what functions?",
            "How does your team communicate and collaborate day-to-day?",
        ],
    },
    "sop": {
        "label": "SOP & Process Follow-Up",
        "description": "Questions about standard operating procedures and documentation",
        "questions": [
            "Which business processes are currently documented as SOPs?",
            "Which processes are in people's heads but not written down?",
            "How often are your SOPs reviewed and updated?",
            "What is your onboarding process for new team members?",
            "What quality control or review processes do you have in place?",
            "Which processes cause the most errors or rework?",
            "Do you have a process for handling customer complaints?",
            "How is institutional knowledge preserved and shared?",
            "What happens when a key person is out sick or on vacation?",
        ],
    },
    "operations_efficiency": {
        "label": "Operations Follow-Up",
        "description": "Questions about operational bottlenecks and efficiency",
        "questions": [
            "What is your biggest operational bottleneck right now?",
            "Which tasks take the most time but add the least value?",
            "How many manual processes could potentially be automated?",
            "Describe your project management approach and tools.",
            "How do you handle scope creep or changing requirements?",
            "What is your capacity - can you take on more work without hiring?",
            "How do you measure operational efficiency today?",
            "What technology integrations would save the most time?",
            "Describe your vendor management process.",
        ],
    },
    "product_service_development": {
        "label": "Product/Service Development Follow-Up",
        "description": "Questions about innovation and product roadmap",
        "questions": [
            "What new products or services are you considering?",
            "How do you decide what to build or offer next?",
            "What is your process for gathering product/service ideas?",
            "How do you test or validate new offerings before full launch?",
            "Which existing offering has the most room for improvement?",
            "What customer problems are you not solving today but could?",
            "How do you price new offerings?",
            "What is your development or creation process from idea to launch?",
        ],
    },
    "revenue_model": {
        "label": "Revenue Model Follow-Up",
        "description": "Questions about pricing, packaging, and monetization",
        "questions": [
            "When was the last time you raised prices?",
            "How do customers react when you discuss pricing?",
            "Do you offer tiered pricing or packages?",
            "What is your most profitable offering and your least profitable?",
            "Have you considered subscription or retainer models?",
            "What is your average deal size and is it trending up or down?",
            "Do you offer free trials, freemium, or demos?",
            "How do you handle pricing for custom or complex projects?",
            "What revenue you currently leave on the table?",
        ],
    },
    "sales_marketing": {
        "label": "Sales & Marketing Follow-Up",
        "description": "Questions about go-to-market strategy and execution",
        "questions": [
            "Describe your current sales process from lead to close.",
            "What marketing channels are you using and which perform best?",
            "What is your current marketing budget and how is it allocated?",
            "Do you have a content marketing strategy?",
            "How do you generate leads today?",
            "What is your conversion rate from lead to customer?",
            "Do you use a CRM? Which one and how consistently?",
            "What is your biggest sales challenge right now?",
            "How do you nurture leads that are not ready to buy?",
            "What is your brand positioning and messaging?",
        ],
    },
    "scaling": {
        "label": "Scaling & Growth Follow-Up",
        "description": "Questions about growth readiness and scalability",
        "questions": [
            "What is preventing you from growing faster right now?",
            "If revenue doubled tomorrow, what would break first?",
            "What systems or processes need to be in place before you can scale?",
            "Are you considering geographic expansion?",
            "Have you explored strategic partnerships or acquisitions?",
            "What is your technology infrastructure's capacity for growth?",
            "How would you fund growth (bootstrapping, debt, equity)?",
            "What is your customer acquisition scalability?",
            "Do you have playbooks that could be replicated in new markets?",
        ],
    },
    "risk_compliance": {
        "label": "Risk & Compliance Follow-Up",
        "description": "Questions about risk management and regulatory compliance",
        "questions": [
            "What keeps you up at night regarding business risk?",
            "Do you have a business continuity or disaster recovery plan?",
            "What happens if your primary revenue stream disappears?",
            "Are there any pending legal or regulatory issues?",
            "How do you handle data privacy and security?",
            "What insurance policies do you carry?",
            "Are there any compliance requirements specific to your industry?",
            "Do you have contracts reviewed by an attorney?",
            "How do you manage key person risk (what if a founder leaves)?",
            "What succession planning have you done?",
        ],
    },
    "strategic_synthesis": {
        "label": "Strategic Synthesis Follow-Up",
        "description": "High-level strategic questions for the final synthesis",
        "questions": [
            "Based on everything discussed, what feels most urgent to address?",
            "Are there any areas we have not covered that you think are important?",
            "What has been tried before that did not work?",
            "Who else is involved in decision-making for changes?",
            "What is your appetite for change - incremental or transformational?",
            "What resources (time, money, people) can you realistically dedicate to improvements?",
            "Is there an upcoming event or deadline that creates urgency?",
            "What does success look like for this engagement?",
        ],
    },
}


class FollowUpQuestionnaireSkill:
    """Provides domain-specific follow-up questions for each agent.

    Each agent can request its own set of follow-up questions to go deeper
    than the initial intake. Questions can also be dynamically generated
    based on findings from the initial analysis.
    """

    # ------------------------------------------------------------------
    # Prompt generation
    # ------------------------------------------------------------------

    def get_prompt(
        self,
        agent_name: str,
        profile: BusinessProfile,
        report: Optional[AgentReport] = None,
    ) -> str:
        """Return a prompt with follow-up questions tailored to the agent's domain.

        Args:
            agent_name: The agent's name (must match a key in FOLLOW_UP_QUESTIONS).
            profile: The business profile for context.
            report: Optional initial report with findings that inform follow-ups.

        Returns:
            A structured follow-up questionnaire prompt.
        """
        questions = self.get_questions(agent_name)
        context = self.format_context(profile, report)

        domain_info = FOLLOW_UP_QUESTIONS.get(agent_name, {})
        label = domain_info.get("label", agent_name.replace("_", " ").title())
        description = domain_info.get("description", "")

        questions_text = "\n".join(f"  {i}. {q}" for i, q in enumerate(questions, 1))

        return (
            f"You are conducting a {label} follow-up interview.\n"
            f"{description}\n\n"
            f"{context}\n\n"
            "Ask the following follow-up questions to gather deeper insights:\n\n"
            f"{questions_text}\n\n"
            "INSTRUCTIONS:\n"
            "1. Ask questions conversationally, adapting based on answers.\n"
            "2. Probe for specific examples and numbers.\n"
            "3. Note any contradictions with initial intake data.\n"
            "4. Identify areas that need further investigation.\n"
            "5. At the end, summarize key new insights discovered."
        )

    def format_context(
        self,
        profile: BusinessProfile,
        report: Optional[AgentReport] = None,
    ) -> str:
        """Build context from the profile and optional initial report.

        Args:
            profile: The business profile.
            report: Optional initial report.

        Returns:
            Formatted context string.
        """
        lines = [
            "BUSINESS CONTEXT:",
            f"  Name: {profile.business_name}",
            f"  Industry: {profile.industry}",
        ]
        if profile.team_size is not None:
            lines.append(f"  Team Size: {profile.team_size}")
        if profile.years_in_operation is not None:
            lines.append(f"  Years: {profile.years_in_operation}")

        if report:
            lines.append("\nINITIAL ANALYSIS FINDINGS:")
            if report.executive_summary:
                summary_preview = report.executive_summary[:200]
                lines.append(f"  Summary: {summary_preview}...")
            if report.findings:
                lines.append("  Key Findings:")
                for f in report.findings[:5]:
                    lines.append(f"    - [{f.finding_type.value}] {f.title}")
            if report.follow_up_questions:
                lines.append("  Analysis-generated follow-ups:")
                for q in report.follow_up_questions:
                    lines.append(f"    - {q}")

        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Question access
    # ------------------------------------------------------------------

    def get_agents(self) -> list[str]:
        """Return all agent names that have follow-up question sets."""
        return list(FOLLOW_UP_QUESTIONS.keys())

    def get_questions(self, agent_name: str) -> list[str]:
        """Return the follow-up questions for a specific agent.

        Args:
            agent_name: Agent identifier matching a key in FOLLOW_UP_QUESTIONS.

        Returns:
            List of question strings.

        Raises:
            ValueError: If the agent name is not recognized.
        """
        domain = FOLLOW_UP_QUESTIONS.get(agent_name)
        if not domain:
            raise ValueError(
                f"Unknown agent '{agent_name}'. "
                f"Valid agents: {', '.join(FOLLOW_UP_QUESTIONS.keys())}"
            )
        return domain["questions"]

    def get_questions_by_finding_type(
        self,
        agent_name: str,
        report: AgentReport,
    ) -> list[str]:
        """Get follow-up questions filtered by the types of findings in a report.

        Prioritizes questions relevant to weaknesses, gaps, and risks found
        in the initial analysis.

        Args:
            agent_name: The agent name.
            report: The initial report with findings.

        Returns:
            Prioritized list of follow-up questions.
        """
        base_questions = self.get_questions(agent_name)

        if not report.findings:
            return base_questions

        # If there are critical findings, add clarifying questions
        critical_findings = report.get_critical_findings()
        finding_questions: list[str] = []

        for finding in critical_findings:
            finding_questions.append(
                f"You identified '{finding.title}' as a risk. "
                "Can you provide more detail on how this is currently being managed?"
            )

        # Combine: finding-driven questions first, then standard questions
        return finding_questions + base_questions

    def get_combined_questions(
        self,
        agent_names: list[str],
    ) -> dict[str, list[str]]:
        """Get follow-up questions for multiple agents.

        Args:
            agent_names: List of agent identifiers.

        Returns:
            Dict mapping agent name to list of questions.
        """
        result = {}
        for name in agent_names:
            try:
                result[name] = self.get_questions(name)
            except ValueError:
                continue
        return result

    def get_all_questions_flat(self) -> list[dict[str, str]]:
        """Return every follow-up question with its agent as a flat list.

        Returns:
            List of dicts with 'agent', 'label', and 'question' keys.
        """
        result = []
        for agent, domain in FOLLOW_UP_QUESTIONS.items():
            for q in domain["questions"]:
                result.append(
                    {"agent": agent, "label": domain["label"], "question": q}
                )
        return result

    def get_total_question_count(self) -> int:
        """Return the total number of follow-up questions across all agents."""
        return sum(
            len(d["questions"]) for d in FOLLOW_UP_QUESTIONS.values()
        )

    # ------------------------------------------------------------------
    # Dynamic question generation prompt
    # ------------------------------------------------------------------

    def get_dynamic_questions_prompt(
        self,
        agent_name: str,
        report: AgentReport,
    ) -> str:
        """Generate a prompt asking the LLM to create additional follow-up questions.

        Based on the specific findings in the initial report, the LLM
        generates targeted follow-up questions beyond the standard set.

        Args:
            agent_name: The agent name.
            report: The initial report.

        Returns:
            A prompt for generating dynamic follow-up questions.
        """
        findings_text = ""
        if report.findings:
            findings_text = "\n".join(
                f"  - [{f.finding_type.value}] {f.title}: {f.description}"
                for f in report.findings
            )

        return (
            f"Based on the following findings from the {agent_name.replace('_', ' ')} "
            "analysis, generate 5-8 targeted follow-up questions that would help "
            "clarify and deepen our understanding.\n\n"
            f"FINDINGS:\n{findings_text}\n\n"
            "Requirements for follow-up questions:\n"
            "1. Each question should be specific and actionable\n"
            "2. Questions should probe for root causes, not symptoms\n"
            "3. Include questions that validate assumptions\n"
            "4. Include questions about what has been tried before\n"
            "5. Include at least one forward-looking question\n"
        )
