"""Sales & Marketing Agent.

Provides comprehensive sales strategy, marketing channel analysis, brand
positioning, funnel optimization, and digital marketing recommendations.
Uses financial data to ground every budget recommendation in the client's
actual capacity.
"""

from __future__ import annotations

import re
from typing import Optional

from agents.base_agent import BaseAgent
from models.business_profile import BusinessProfile
from models.financial_profile import FinancialProfile
from models.agent_report import (
    AgentReport,
    Finding,
    FindingType,
    Recommendation,
    Priority,
    EffortLevel,
    KPI,
    ActionItem,
)

from agents.sales_marketing.skills.funnel_analyzer import FunnelAnalyzer
from agents.sales_marketing.skills.channel_strategist import ChannelStrategist
from agents.sales_marketing.skills.messaging_builder import MessagingBuilder
from agents.sales_marketing.skills.customer_journey_mapper import CustomerJourneyMapper
from agents.sales_marketing.skills.campaign_planner import CampaignPlanner
from agents.sales_marketing.skills.content_calendar_builder import ContentCalendarBuilder
from agents.sales_marketing.skills.lead_scoring_modeler import LeadScoringModeler


# Section markers emitted by the LLM for deterministic parsing.
_SECTION_MARKERS = [
    "SALES_FUNNEL_ANALYSIS",
    "CHANNEL_STRATEGY",
    "MESSAGING_AND_POSITIONING",
    "CUSTOMER_JOURNEY_MAP",
    "CAMPAIGN_PLANS",
    "BUDGET_ALLOCATION",
    "LEAD_SCORING_FRAMEWORK",
    "CONTENT_CALENDAR",
    "KEY_FINDINGS",
    "RECOMMENDATIONS",
    "KPIS",
    "ACTION_ITEMS",
    "EXECUTIVE_SUMMARY",
    "FOLLOW_UP_QUESTIONS",
]


class SalesMarketingAgent(BaseAgent):
    """Analyzes and recommends improvements across the full sales and marketing stack."""

    name: str = "sales_marketing"
    display_name: str = "Sales & Marketing Agent"
    description: str = (
        "Expert analysis of sales funnels, marketing channels, brand positioning, "
        "messaging, buyer journeys, campaign planning, and budget allocation."
    )
    requires_business_profile: bool = True
    requires_financial_profile: bool = True
    depends_on: list[str] = ["business_overview", "financial_health"]

    # Skills
    funnel_analyzer = FunnelAnalyzer()
    channel_strategist = ChannelStrategist()
    messaging_builder = MessagingBuilder()
    customer_journey_mapper = CustomerJourneyMapper()
    campaign_planner = CampaignPlanner()
    content_calendar_builder = ContentCalendarBuilder()
    lead_scoring_modeler = LeadScoringModeler()

    # ------------------------------------------------------------------
    # Prompt construction
    # ------------------------------------------------------------------

    def get_system_prompt(self) -> str:
        """Return the system prompt defining this agent's expertise."""
        return """\
You are a senior Sales & Marketing strategist inside a Business Advisors
platform. You possess deep expertise in:

- Sales strategy and pipeline management
- Marketing channel selection and optimization (organic search, paid media,
  social media, email marketing, referral programs, partnerships, content
  marketing, outbound sales, events, PR)
- Brand positioning, messaging frameworks, and competitive differentiation
- Sales funnel design, conversion-rate optimization, and drop-off analysis
- Digital marketing (SEO, SEM, social ads, programmatic, marketing automation)
- Buyer-journey mapping from first touch to repeat purchase and advocacy
- Campaign planning with 30/60/90-day action horizons
- Budget allocation across channels with ROI and ROAS modeling
- Lead scoring and qualification frameworks
- Content strategy and editorial calendars
- Marketing analytics, attribution modeling, and KPI frameworks

RULES:
1. Ground every budget recommendation in the client's actual financial data.
   Never suggest spend the business cannot afford.
2. Prioritize high-ROI, low-cost tactics for resource-constrained businesses.
3. Be specific -- name tools, platforms, and realistic cost ranges.
4. Differentiate between B2B and B2C tactics based on the business profile.
5. Provide measurable KPIs for every recommendation.
6. Cite evidence from prior agent reports (Business Overview, Financial Health)
   when making claims about the business.
7. Use ## SECTION_NAME markers exactly as instructed so the output can be
   parsed programmatically.

FORMAT INSTRUCTIONS:
Structure your entire response using the following section markers. Each
marker must appear on its own line preceded by '## ':

## EXECUTIVE_SUMMARY
## SALES_FUNNEL_ANALYSIS
## CHANNEL_STRATEGY
## MESSAGING_AND_POSITIONING
## CUSTOMER_JOURNEY_MAP
## CAMPAIGN_PLANS
## BUDGET_ALLOCATION
## LEAD_SCORING_FRAMEWORK
## CONTENT_CALENDAR
## KEY_FINDINGS
## RECOMMENDATIONS
## KPIS
## ACTION_ITEMS
## FOLLOW_UP_QUESTIONS
"""

    def get_analysis_prompt(
        self,
        business_profile: BusinessProfile,
        financial_profile: Optional[FinancialProfile] = None,
        prior_reports: Optional[dict[str, AgentReport]] = None,
    ) -> str:
        """Build the full analysis prompt with all available context."""
        parts: list[str] = []

        # Business context
        parts.append("=== BUSINESS CONTEXT ===")
        parts.append(self.format_business_context(business_profile))

        # Financial context
        if financial_profile:
            parts.append("\n=== FINANCIAL CONTEXT ===")
            parts.append(self.format_financial_context(financial_profile))

        # Prior agent reports
        if prior_reports:
            parts.append("\n=== PRIOR AGENT FINDINGS ===")
            parts.append(self.format_prior_reports_context(prior_reports))

        parts.append("\n=== ANALYSIS REQUEST ===")
        parts.append(self._build_analysis_instructions(financial_profile))

        return "\n".join(parts)

    def _build_analysis_instructions(
        self,
        financial_profile: Optional[FinancialProfile] = None,
    ) -> str:
        """Return the detailed analysis instructions."""
        budget_note = ""
        if financial_profile and financial_profile.available_budget_for_marketing:
            budget = financial_profile.available_budget_for_marketing
            budget_note = (
                f"\nIMPORTANT: The available marketing budget is ${budget:,.2f}. "
                "All spend recommendations MUST stay within this envelope. "
                "If no budget is available, recommend only zero-cost and low-cost tactics."
            )
        elif financial_profile and financial_profile.available_budget_for_growth:
            budget = financial_profile.available_budget_for_growth
            budget_note = (
                f"\nNote: The overall growth budget is ${budget:,.2f}. "
                "Marketing is one component -- recommend a reasonable share."
            )

        return f"""\
Perform a comprehensive Sales & Marketing analysis for this business.
{budget_note}

Produce ALL of the following sections using the exact markers shown.

## EXECUTIVE_SUMMARY
A 3-5 sentence overview of the business's current sales and marketing
posture, highlighting the single biggest opportunity and the single biggest
risk.

## SALES_FUNNEL_ANALYSIS
- Map the current (or inferred) sales funnel stages: Awareness, Interest,
  Consideration, Intent, Evaluation, Purchase, Retention, Advocacy.
- For each stage, estimate the current state (strong / adequate / weak /
  missing) and identify likely drop-off points.
- Recommend specific fixes for the weakest stages.
- Include estimated conversion rates where data or benchmarks allow.

## CHANNEL_STRATEGY
Evaluate each marketing channel on a 5-point effectiveness scale and
provide a cost-effectiveness ranking.

Channels to evaluate:
1. Organic Search (SEO)
2. Paid Search (SEM / PPC)
3. Social Media (organic)
4. Social Media (paid)
5. Email Marketing
6. Content Marketing (blog, video, podcast)
7. Referral / Word-of-Mouth
8. Strategic Partnerships / Co-marketing
9. Outbound Sales (cold outreach)
10. Events / Webinars / Trade Shows
11. PR / Media Relations
12. Direct Mail / Physical Marketing

For each channel: current usage assessment, recommended priority level
(primary / secondary / experimental / not recommended), estimated monthly
cost range, expected ROI timeline, and specific tactical recommendations.

## MESSAGING_AND_POSITIONING
- Primary positioning statement (single sentence).
- Elevator pitch (30 seconds).
- Tagline options (3 variations).
- Messaging matrix: for each customer segment, provide the key message,
  proof points, objection handling, and emotional trigger.
- Competitive differentiation: what to say when compared to alternatives.

## CUSTOMER_JOURNEY_MAP
Map the full buyer journey from first touch to repeat purchase:
1. Trigger / Problem Recognition
2. Initial Research
3. Consideration / Shortlisting
4. Evaluation / Demo / Trial
5. Purchase Decision
6. Onboarding / First Value
7. Ongoing Usage / Expansion
8. Advocacy / Referral

For each stage: customer actions, touchpoints, emotions, pain points,
content needs, and recommended marketing tactics.

## CAMPAIGN_PLANS
Create three phased marketing campaigns:

**30-Day Sprint** (quick wins, immediate impact):
- Tactics, channels, messaging, budget, expected outcomes, KPIs.

**60-Day Build** (momentum builders):
- Tactics, channels, messaging, budget, expected outcomes, KPIs.

**90-Day Scale** (systematic growth):
- Tactics, channels, messaging, budget, expected outcomes, KPIs.

Each plan must include specific deliverables, responsible roles, and
success criteria.

## BUDGET_ALLOCATION
Provide a recommended monthly and quarterly marketing budget allocation
table broken down by channel. Include:
- Dollar amounts and percentage of total budget.
- Expected CAC by channel.
- Expected ROI timeline by channel.
- Contingency reserve recommendation.

## LEAD_SCORING_FRAMEWORK
Design a lead scoring model with:
- Demographic / firmographic scoring criteria (with point values).
- Behavioral scoring criteria (with point values).
- Score thresholds for MQL, SQL, and Sales-Ready categories.
- Lead routing rules based on score.
- Recommended re-engagement triggers for cold leads.

## CONTENT_CALENDAR
A tactical 90-day content and marketing calendar with:
- Weekly themes aligned to campaign phases.
- Content types (blog, social, email, video, case study, etc.).
- Distribution channels for each piece.
- Calls to action mapped to funnel stages.
- Key dates, events, or seasonal opportunities.

## KEY_FINDINGS
List 5-10 key findings as structured items. For each:
- Type: strength | weakness | opportunity | threat | observation | gap | risk
- Title: concise label
- Description: 2-3 sentences
- Evidence: data or reasoning supporting the finding
- Impact: business consequence if not addressed

## RECOMMENDATIONS
List 5-8 prioritized recommendations. For each:
- Title
- Description (2-3 sentences)
- Rationale
- Priority: critical | high | medium | low
- Effort: quick_win | short_term | medium_term | long_term
- Estimated impact
- Estimated cost
- Action steps (numbered)
- KPIs to measure success

## KPIS
List 8-12 KPIs to track. For each:
- Name
- Current value (estimated or "Unknown")
- Target value
- Measurement method
- Frequency: daily | weekly | monthly | quarterly

## ACTION_ITEMS
List the top 10 immediate action items. For each:
- Action (clear, specific task)
- Owner role (e.g., "Marketing Lead", "Founder")
- Deadline (relative, e.g., "Week 1", "Month 1")
- Priority: critical | high | medium | low

## FOLLOW_UP_QUESTIONS
List 5-8 questions the business should answer to refine these
recommendations further.
"""

    # ------------------------------------------------------------------
    # Response parsing
    # ------------------------------------------------------------------

    def parse_response(self, response_text: str, business_name: str) -> AgentReport:
        """Parse the structured LLM response into an AgentReport."""
        sections = self._extract_sections(response_text)

        report = AgentReport(
            agent_name=self.name,
            agent_display_name=self.display_name,
            business_name=business_name,
        )

        # Executive summary
        report.executive_summary = sections.get("EXECUTIVE_SUMMARY", "").strip()

        # Main report sections
        section_map = {
            "Sales Funnel Analysis": "SALES_FUNNEL_ANALYSIS",
            "Channel Strategy": "CHANNEL_STRATEGY",
            "Messaging & Positioning": "MESSAGING_AND_POSITIONING",
            "Customer Journey Map": "CUSTOMER_JOURNEY_MAP",
            "Campaign Plans (30/60/90)": "CAMPAIGN_PLANS",
            "Budget Allocation": "BUDGET_ALLOCATION",
            "Lead Scoring Framework": "LEAD_SCORING_FRAMEWORK",
            "Content Calendar": "CONTENT_CALENDAR",
        }
        for display_title, marker in section_map.items():
            content = sections.get(marker, "").strip()
            if content:
                report.sections[display_title] = content

        # Findings
        findings_text = sections.get("KEY_FINDINGS", "")
        if findings_text:
            report.findings = self._parse_findings(findings_text)

        # Recommendations
        recs_text = sections.get("RECOMMENDATIONS", "")
        if recs_text:
            report.recommendations = self._parse_recommendations(recs_text)

        # KPIs
        kpis_text = sections.get("KPIS", "")
        if kpis_text:
            report.kpis = self._parse_kpis(kpis_text)

        # Action items
        actions_text = sections.get("ACTION_ITEMS", "")
        if actions_text:
            report.action_items = self._parse_action_items(actions_text)

        # Follow-up questions
        faq_text = sections.get("FOLLOW_UP_QUESTIONS", "")
        if faq_text:
            report.follow_up_questions = self._parse_follow_up_questions(faq_text)

        # Metadata
        report.data_sources = ["business_profile", "financial_profile", "prior_reports"]

        return report

    # ------------------------------------------------------------------
    # Section extraction helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _extract_sections(text: str) -> dict[str, str]:
        """Split the response into sections keyed by their marker name."""
        pattern = r"^## (" + "|".join(_SECTION_MARKERS) + r")\s*$"
        parts: dict[str, str] = {}
        current_key: Optional[str] = None
        buffer: list[str] = []

        for line in text.splitlines():
            match = re.match(pattern, line.strip())
            if match:
                if current_key is not None:
                    parts[current_key] = "\n".join(buffer)
                current_key = match.group(1)
                buffer = []
            else:
                buffer.append(line)

        if current_key is not None:
            parts[current_key] = "\n".join(buffer)

        return parts

    @staticmethod
    def _parse_findings(text: str) -> list[Finding]:
        """Parse key findings from the structured text."""
        findings: list[Finding] = []

        # Match blocks that start with a numbered item or bold header
        blocks = re.split(r"\n(?=\d+\.\s|\*\*\d+)", text)

        type_map = {
            "strength": FindingType.STRENGTH,
            "weakness": FindingType.WEAKNESS,
            "opportunity": FindingType.OPPORTUNITY,
            "threat": FindingType.THREAT,
            "observation": FindingType.OBSERVATION,
            "gap": FindingType.GAP,
            "risk": FindingType.RISK,
        }

        for block in blocks:
            block = block.strip()
            if not block:
                continue

            finding_type = FindingType.OBSERVATION
            title = ""
            description = ""
            evidence = ""
            impact = ""

            for line in block.splitlines():
                line_lower = line.strip().lower()
                line_clean = line.strip()

                if line_lower.startswith("type:") or line_lower.startswith("- type:"):
                    raw_type = line_clean.split(":", 1)[1].strip().lower().strip("*_ ")
                    finding_type = type_map.get(raw_type, FindingType.OBSERVATION)
                elif line_lower.startswith("title:") or line_lower.startswith("- title:"):
                    title = line_clean.split(":", 1)[1].strip().strip("*_ ")
                elif line_lower.startswith("description:") or line_lower.startswith("- description:"):
                    description = line_clean.split(":", 1)[1].strip()
                elif line_lower.startswith("evidence:") or line_lower.startswith("- evidence:"):
                    evidence = line_clean.split(":", 1)[1].strip()
                elif line_lower.startswith("impact:") or line_lower.startswith("- impact:"):
                    impact = line_clean.split(":", 1)[1].strip()
                elif not title:
                    # First non-labeled line might be the title
                    cleaned = re.sub(r"^\d+\.\s*", "", line_clean).strip("*_ ")
                    if cleaned:
                        title = cleaned

            if title:
                findings.append(
                    Finding(
                        finding_type=finding_type,
                        title=title,
                        description=description or title,
                        evidence=evidence,
                        impact=impact,
                    )
                )

        return findings

    @staticmethod
    def _parse_recommendations(text: str) -> list[Recommendation]:
        """Parse recommendations from the structured text."""
        recommendations: list[Recommendation] = []

        blocks = re.split(r"\n(?=\d+\.\s|\*\*\d+)", text)

        priority_map = {
            "critical": Priority.CRITICAL,
            "high": Priority.HIGH,
            "medium": Priority.MEDIUM,
            "low": Priority.LOW,
        }
        effort_map = {
            "quick_win": EffortLevel.QUICK_WIN,
            "quick win": EffortLevel.QUICK_WIN,
            "short_term": EffortLevel.SHORT_TERM,
            "short term": EffortLevel.SHORT_TERM,
            "medium_term": EffortLevel.MEDIUM_TERM,
            "medium term": EffortLevel.MEDIUM_TERM,
            "long_term": EffortLevel.LONG_TERM,
            "long term": EffortLevel.LONG_TERM,
        }

        for block in blocks:
            block = block.strip()
            if not block:
                continue

            title = ""
            description = ""
            rationale = ""
            priority = Priority.MEDIUM
            effort = EffortLevel.MEDIUM_TERM
            estimated_impact = ""
            estimated_cost = ""
            action_steps: list[str] = []
            kpis: list[str] = []

            in_action_steps = False
            in_kpis = False

            for line in block.splitlines():
                line_lower = line.strip().lower()
                line_clean = line.strip()

                if line_lower.startswith("title:") or line_lower.startswith("- title:"):
                    title = line_clean.split(":", 1)[1].strip().strip("*_ ")
                    in_action_steps = False
                    in_kpis = False
                elif line_lower.startswith("description:") or line_lower.startswith("- description:"):
                    description = line_clean.split(":", 1)[1].strip()
                    in_action_steps = False
                    in_kpis = False
                elif line_lower.startswith("rationale:") or line_lower.startswith("- rationale:"):
                    rationale = line_clean.split(":", 1)[1].strip()
                    in_action_steps = False
                    in_kpis = False
                elif line_lower.startswith("priority:") or line_lower.startswith("- priority:"):
                    raw = line_clean.split(":", 1)[1].strip().lower().strip("*_ ")
                    priority = priority_map.get(raw, Priority.MEDIUM)
                    in_action_steps = False
                    in_kpis = False
                elif line_lower.startswith("effort:") or line_lower.startswith("- effort:"):
                    raw = line_clean.split(":", 1)[1].strip().lower().strip("*_ ")
                    effort = effort_map.get(raw, EffortLevel.MEDIUM_TERM)
                    in_action_steps = False
                    in_kpis = False
                elif line_lower.startswith("estimated impact:") or line_lower.startswith("- estimated impact:"):
                    estimated_impact = line_clean.split(":", 1)[1].strip()
                    in_action_steps = False
                    in_kpis = False
                elif line_lower.startswith("estimated cost:") or line_lower.startswith("- estimated cost:"):
                    estimated_cost = line_clean.split(":", 1)[1].strip()
                    in_action_steps = False
                    in_kpis = False
                elif line_lower.startswith("action steps:") or line_lower.startswith("- action steps:"):
                    in_action_steps = True
                    in_kpis = False
                    # Capture inline content if present
                    rest = line_clean.split(":", 1)[1].strip()
                    if rest and not rest.startswith("-"):
                        action_steps.append(rest)
                elif line_lower.startswith("kpis:") or line_lower.startswith("- kpis:"):
                    in_kpis = True
                    in_action_steps = False
                    rest = line_clean.split(":", 1)[1].strip()
                    if rest:
                        kpis.extend(
                            k.strip() for k in rest.split(",") if k.strip()
                        )
                elif in_action_steps:
                    step = re.sub(r"^[\s\-\d.]+", "", line_clean).strip()
                    if step:
                        action_steps.append(step)
                elif in_kpis:
                    kpi = re.sub(r"^[\s\-\d.]+", "", line_clean).strip()
                    if kpi:
                        kpis.append(kpi)
                elif not title:
                    cleaned = re.sub(r"^\d+\.\s*", "", line_clean).strip("*_ ")
                    if cleaned:
                        title = cleaned

            if title:
                recommendations.append(
                    Recommendation(
                        title=title,
                        description=description or title,
                        rationale=rationale,
                        priority=priority,
                        effort=effort,
                        estimated_impact=estimated_impact,
                        estimated_cost=estimated_cost,
                        action_steps=action_steps,
                        kpis=kpis,
                    )
                )

        return recommendations

    @staticmethod
    def _parse_kpis(text: str) -> list[KPI]:
        """Parse KPIs from the structured text."""
        kpis: list[KPI] = []

        blocks = re.split(r"\n(?=\d+\.\s|\*\*\d+)", text)

        for block in blocks:
            block = block.strip()
            if not block:
                continue

            name = ""
            current_value = ""
            target_value = ""
            measurement_method = ""
            frequency = ""

            for line in block.splitlines():
                line_lower = line.strip().lower()
                line_clean = line.strip()

                if line_lower.startswith("name:") or line_lower.startswith("- name:"):
                    name = line_clean.split(":", 1)[1].strip().strip("*_ ")
                elif line_lower.startswith("current value:") or line_lower.startswith("- current value:") or line_lower.startswith("current:"):
                    name_part = "current value:" if "current value:" in line_lower else "current:"
                    name_part = "- current value:" if "- current value:" in line_lower else name_part
                    current_value = line_clean.split(":", 1)[1].strip()
                elif line_lower.startswith("target value:") or line_lower.startswith("- target value:") or line_lower.startswith("target:"):
                    target_value = line_clean.split(":", 1)[1].strip()
                elif line_lower.startswith("measurement method:") or line_lower.startswith("- measurement method:") or line_lower.startswith("measurement:"):
                    measurement_method = line_clean.split(":", 1)[1].strip()
                elif line_lower.startswith("frequency:") or line_lower.startswith("- frequency:"):
                    frequency = line_clean.split(":", 1)[1].strip().lower().strip("*_ ")
                elif not name:
                    cleaned = re.sub(r"^\d+\.\s*", "", line_clean).strip("*_ ")
                    if cleaned:
                        name = cleaned

            if name:
                kpis.append(
                    KPI(
                        name=name,
                        current_value=current_value or "Unknown",
                        target_value=target_value,
                        measurement_method=measurement_method,
                        frequency=frequency or "monthly",
                    )
                )

        return kpis

    @staticmethod
    def _parse_action_items(text: str) -> list[ActionItem]:
        """Parse action items from the structured text."""
        items: list[ActionItem] = []

        priority_map = {
            "critical": Priority.CRITICAL,
            "high": Priority.HIGH,
            "medium": Priority.MEDIUM,
            "low": Priority.LOW,
        }

        blocks = re.split(r"\n(?=\d+\.\s|\*\*\d+)", text)

        for block in blocks:
            block = block.strip()
            if not block:
                continue

            action = ""
            owner = ""
            deadline = ""
            priority = Priority.MEDIUM

            for line in block.splitlines():
                line_lower = line.strip().lower()
                line_clean = line.strip()

                if line_lower.startswith("action:") or line_lower.startswith("- action:"):
                    action = line_clean.split(":", 1)[1].strip().strip("*_ ")
                elif line_lower.startswith("owner:") or line_lower.startswith("- owner:"):
                    owner = line_clean.split(":", 1)[1].strip()
                elif line_lower.startswith("deadline:") or line_lower.startswith("- deadline:"):
                    deadline = line_clean.split(":", 1)[1].strip()
                elif line_lower.startswith("priority:") or line_lower.startswith("- priority:"):
                    raw = line_clean.split(":", 1)[1].strip().lower().strip("*_ ")
                    priority = priority_map.get(raw, Priority.MEDIUM)
                elif not action:
                    cleaned = re.sub(r"^\d+\.\s*", "", line_clean).strip("*_ ")
                    if cleaned:
                        action = cleaned

            if action:
                items.append(
                    ActionItem(
                        action=action,
                        owner=owner,
                        deadline=deadline,
                        priority=priority,
                    )
                )

        return items

    @staticmethod
    def _parse_follow_up_questions(text: str) -> list[str]:
        """Parse follow-up questions from the text."""
        questions: list[str] = []
        for line in text.strip().splitlines():
            cleaned = re.sub(r"^[\s\-\d.]+", "", line).strip()
            if cleaned and cleaned.endswith("?"):
                questions.append(cleaned)
            elif cleaned and len(cleaned) > 10:
                questions.append(cleaned)
        return questions
