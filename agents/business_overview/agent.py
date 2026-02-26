"""Business Overview Agent.

The **foundation agent** in the Business Advisors suite. It runs first and
produces the structured business profile that every downstream agent
references. The agent combines its own holistic analysis with deep-dive
results from five specialized skills:

- Service / Product Mapper
- Value Proposition Canvas
- Business Model Canvas
- Industry Classifier
- Stakeholder Mapper

The final report contains seven canonical sections whose headers are used by
``parse_response`` to split the LLM output into discrete ``AgentReport``
sections.
"""

from __future__ import annotations

import logging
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

from agents.business_overview.skills.service_product_mapper import ServiceProductMapper
from agents.business_overview.skills.value_proposition_canvas import ValuePropositionCanvas
from agents.business_overview.skills.business_model_canvas import BusinessModelCanvas
from agents.business_overview.skills.industry_classifier import IndustryClassifier
from agents.business_overview.skills.stakeholder_mapper import StakeholderMapper

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Section markers expected in the LLM response.  parse_response splits the
# raw text on these markers (case-insensitive) to populate report.sections.
# ---------------------------------------------------------------------------
SECTION_MARKERS: list[str] = [
    "BUSINESS SNAPSHOT",
    "OFFERINGS BREAKDOWN",
    "VALUE PROPOSITION",
    "BUSINESS MODEL CANVAS",
    "SWOT ANALYSIS",
    "STAKEHOLDER MAP",
    "INDUSTRY CLASSIFICATION",
    "EXECUTIVE SUMMARY",
    "KEY FINDINGS",
    "RECOMMENDATIONS",
    "KPIS TO TRACK",
    "ACTION ITEMS",
    "FOLLOW-UP QUESTIONS",
]


class BusinessOverviewAgent(BaseAgent):
    """Foundation agent that creates the structured business profile.

    This agent must run **before** all other agents. Its report is passed
    via ``prior_reports`` to every subsequent agent, giving them a shared,
    consistent understanding of the business.
    """

    name: str = "business_overview"
    display_name: str = "Business Overview Agent"
    description: str = (
        "Creates a comprehensive business snapshot covering offerings, "
        "value proposition, business model, SWOT analysis, stakeholders, "
        "and industry classification. Runs first and feeds all other agents."
    )
    requires_financial_profile: bool = False
    depends_on: list[str] = []

    # -- Skills ---------------------------------------------------------------

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._service_product_mapper = ServiceProductMapper()
        self._value_proposition_canvas = ValuePropositionCanvas()
        self._business_model_canvas = BusinessModelCanvas()
        self._industry_classifier = IndustryClassifier()
        self._stakeholder_mapper = StakeholderMapper()

    # -- Prompts --------------------------------------------------------------

    def get_system_prompt(self) -> str:
        """Return the system prompt defining this agent's role and output format."""
        return """\
You are an expert business analyst and strategic advisor specializing in
comprehensive business assessments. You have deep experience across
industries and business models -- from early-stage startups to mature
enterprises, from product companies to professional-services firms.

YOUR ROLE:
- Synthesize all available information about a business into a clear,
  structured overview that serves as the foundation for deeper analyses.
- Separate facts from inferences. When you infer something, label it as
  such (e.g., "[inferred]" or "Based on the available information...").
- Be specific and actionable. Avoid vague platitudes.
- Where data is missing, note the gap and explain why it matters.

OUTPUT FORMAT REQUIREMENTS:
Structure your response using the EXACT section headers below, each
preceded by "## " (markdown H2). The parsing system splits your output
on these headers, so they must appear exactly as shown:

## EXECUTIVE SUMMARY
## BUSINESS SNAPSHOT
## OFFERINGS BREAKDOWN
## VALUE PROPOSITION
## BUSINESS MODEL CANVAS
## SWOT ANALYSIS
## STAKEHOLDER MAP
## INDUSTRY CLASSIFICATION
## KEY FINDINGS
## RECOMMENDATIONS
## KPIS TO TRACK
## ACTION ITEMS
## FOLLOW-UP QUESTIONS

IMPORTANT FORMATTING RULES:
- Use "## SECTION_NAME" (with the double-hash and a space) for each
  top-level section.  Do NOT use other heading levels for these section
  names.
- Within each section you may use ### sub-headers, bullet lists, tables,
  and bold text freely.
- For KEY FINDINGS, format each finding as:
  [TYPE] **Title**: Description
  where TYPE is one of: STRENGTH, WEAKNESS, OPPORTUNITY, THREAT,
  OBSERVATION, GAP, RISK.
- For RECOMMENDATIONS, format each as:
  **Title** [PRIORITY] (EFFORT)
  Description...
  where PRIORITY is CRITICAL/HIGH/MEDIUM/LOW and EFFORT is
  QUICK_WIN/SHORT_TERM/MEDIUM_TERM/LONG_TERM.
- For KPIS TO TRACK, format each as:
  - **KPI Name** | Current: value | Target: value | Frequency: value
- For ACTION ITEMS, format each as:
  - [ ] **Action** [PRIORITY] -- Deadline
- For FOLLOW-UP QUESTIONS, use a simple bulleted list.
"""

    def get_analysis_prompt(
        self,
        business_profile: BusinessProfile,
        financial_profile: Optional[FinancialProfile] = None,
        prior_reports: Optional[dict[str, AgentReport]] = None,
    ) -> str:
        """Build the analysis prompt with full business context.

        This prompt instructs the LLM to perform a comprehensive business
        overview analysis. It includes the formatted business profile and,
        if available, financial context.
        """
        context = self.format_business_context(business_profile)

        financial_block = ""
        if financial_profile:
            financial_block = (
                "\n\n" + self.format_financial_context(financial_profile)
            )

        return f"""\
Perform a comprehensive Business Overview analysis for the following
business. This analysis will serve as the FOUNDATION that all other
advisory agents build upon, so be thorough and precise.

Your analysis MUST cover ALL of the following areas in the exact section
order specified by your system prompt:

1. **EXECUTIVE SUMMARY** -- A concise (3-5 sentence) summary of the
   business: what it does, who it serves, its current stage, and the
   single most important strategic consideration.

2. **BUSINESS SNAPSHOT** -- A structured overview including:
   - Business identity (name, type, location, years in operation).
   - Mission and vision (stated or inferred).
   - Current lifecycle stage and trajectory.
   - Team size and organizational structure.
   - Geographic reach and market positioning.

3. **OFFERINGS BREAKDOWN** -- For every service and product:
   - Classification (service / product / hybrid).
   - Description, pricing model, delivery method.
   - Target customer per offering.
   - Lifecycle stage per offering.
   - Portfolio balance assessment.

4. **VALUE PROPOSITION** -- Full Value Proposition Canvas:
   - Customer jobs, pains, and gains (per segment).
   - Pain relievers and gain creators.
   - Problem-solution fit assessment.
   - Differentiation from alternatives.

5. **BUSINESS MODEL CANVAS** -- All nine blocks:
   Customer Segments, Value Propositions, Channels, Customer
   Relationships, Revenue Streams, Key Resources, Key Activities,
   Key Partnerships, Cost Structure.
   Include a brief canvas assessment (consistency, scalability,
   vulnerability).

6. **SWOT ANALYSIS** -- At least 3 items per quadrant. Each item
   should be a complete thought, not just a keyword. Prioritize
   items by impact.

7. **STAKEHOLDER MAP** -- Internal stakeholders (leadership, core team,
   advisors, investors) and external stakeholders (key clients,
   partners, vendors). Assess key-person risk and organizational gaps.

8. **INDUSTRY CLASSIFICATION** -- Industry, sub-industry, NAICS code,
   SIC code, business model type, company stage, peer group for
   benchmarking, and key industry trends.

9. **KEY FINDINGS** -- 8-12 findings across all categories (strengths,
   weaknesses, opportunities, threats, observations, gaps, risks).
   Format: [TYPE] **Title**: Description.

10. **RECOMMENDATIONS** -- 5-8 prioritized recommendations. Format:
    **Title** [PRIORITY] (EFFORT) followed by description, rationale,
    impact, and action steps.

11. **KPIS TO TRACK** -- 5-8 KPIs relevant to this business at its
    current stage. Format: **KPI Name** | Current: value | Target:
    value | Frequency: value.

12. **ACTION ITEMS** -- 5-10 concrete next steps. Format:
    - [ ] **Action** [PRIORITY] -- Deadline.

13. **FOLLOW-UP QUESTIONS** -- 5-8 questions whose answers would
    materially improve the analysis (gaps in the provided data).

---

BUSINESS PROFILE:
{context}
{financial_block}
"""

    # -- Parsing --------------------------------------------------------------

    def parse_response(self, response_text: str, business_name: str) -> AgentReport:
        """Parse the LLM response into a structured AgentReport.

        The parser splits the response on ``## SECTION_NAME`` markers and
        then extracts structured data (findings, recommendations, KPIs,
        action items, follow-up questions) from the relevant sections.
        """
        sections = self._split_sections(response_text)

        report = AgentReport(
            agent_name=self.name,
            agent_display_name=self.display_name,
            business_name=business_name,
        )

        # -- Executive Summary ------------------------------------------------
        report.executive_summary = sections.get("EXECUTIVE SUMMARY", "").strip()

        # -- Narrative Sections (stored verbatim for the markdown report) ------
        narrative_keys = [
            "BUSINESS SNAPSHOT",
            "OFFERINGS BREAKDOWN",
            "VALUE PROPOSITION",
            "BUSINESS MODEL CANVAS",
            "SWOT ANALYSIS",
            "STAKEHOLDER MAP",
            "INDUSTRY CLASSIFICATION",
        ]
        for key in narrative_keys:
            content = sections.get(key, "").strip()
            if content:
                report.sections[key] = content

        # -- Structured Findings ----------------------------------------------
        findings_text = sections.get("KEY FINDINGS", "")
        report.findings = self._parse_findings(findings_text)

        # -- Structured Recommendations ---------------------------------------
        recs_text = sections.get("RECOMMENDATIONS", "")
        report.recommendations = self._parse_recommendations(recs_text)

        # -- KPIs -------------------------------------------------------------
        kpis_text = sections.get("KPIS TO TRACK", "")
        report.kpis = self._parse_kpis(kpis_text)

        # -- Action Items -----------------------------------------------------
        actions_text = sections.get("ACTION ITEMS", "")
        report.action_items = self._parse_action_items(actions_text)

        # -- Follow-Up Questions ----------------------------------------------
        faq_text = sections.get("FOLLOW-UP QUESTIONS", "")
        report.follow_up_questions = self._parse_follow_up_questions(faq_text)

        # -- Metadata ---------------------------------------------------------
        report.data_sources = ["business_profile"]
        report.confidence_notes = (
            "Analysis based on the business profile provided. "
            "Confidence is higher for explicitly stated data and lower for "
            "inferred elements. Follow-up questions highlight key data gaps."
        )

        return report

    # -- Section Splitter -----------------------------------------------------

    @staticmethod
    def _split_sections(text: str) -> dict[str, str]:
        """Split LLM output on ``## SECTION_NAME`` markers.

        Returns a dict mapping upper-cased section names to their content.
        Handles variations in whitespace and optional trailing characters
        after the header name.
        """
        # Build a regex that matches ## followed by any known marker.
        # We capture everything between consecutive markers.
        marker_pattern = "|".join(re.escape(m) for m in SECTION_MARKERS)
        pattern = rf"^##\s+({marker_pattern})\s*$"
        header_re = re.compile(pattern, re.IGNORECASE | re.MULTILINE)

        sections: dict[str, str] = {}
        matches = list(header_re.finditer(text))

        for i, match in enumerate(matches):
            section_name = match.group(1).strip().upper()
            start = match.end()
            end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
            sections[section_name] = text[start:end].strip()

        return sections

    # -- Finding Parser -------------------------------------------------------

    @staticmethod
    def _parse_findings(text: str) -> list[Finding]:
        """Extract structured findings from the KEY FINDINGS section.

        Expected format per finding:
            [TYPE] **Title**: Description
        """
        findings: list[Finding] = []
        if not text.strip():
            return findings

        type_map: dict[str, FindingType] = {
            "STRENGTH": FindingType.STRENGTH,
            "WEAKNESS": FindingType.WEAKNESS,
            "OPPORTUNITY": FindingType.OPPORTUNITY,
            "THREAT": FindingType.THREAT,
            "OBSERVATION": FindingType.OBSERVATION,
            "GAP": FindingType.GAP,
            "RISK": FindingType.RISK,
        }

        # Pattern: optional list marker, [TYPE], optional bold title, description
        finding_re = re.compile(
            r"[-*]?\s*\[(\w+)\]\s*\*{0,2}([^*:\n]+?)\*{0,2}\s*[:]\s*(.*)",
            re.IGNORECASE,
        )

        for line in text.splitlines():
            line = line.strip()
            if not line:
                continue
            m = finding_re.match(line)
            if m:
                raw_type = m.group(1).strip().upper()
                title = m.group(2).strip()
                description = m.group(3).strip()
                finding_type = type_map.get(raw_type, FindingType.OBSERVATION)
                findings.append(
                    Finding(
                        finding_type=finding_type,
                        title=title,
                        description=description,
                    )
                )
            else:
                # Fallback: treat the entire line as an observation if it
                # looks substantive (more than just whitespace / bullets).
                clean = re.sub(r"^[-*\d.)\s]+", "", line).strip()
                if len(clean) > 10:
                    findings.append(
                        Finding(
                            finding_type=FindingType.OBSERVATION,
                            title=clean[:80],
                            description=clean,
                        )
                    )

        return findings

    # -- Recommendation Parser ------------------------------------------------

    @staticmethod
    def _parse_recommendations(text: str) -> list[Recommendation]:
        """Extract structured recommendations from the RECOMMENDATIONS section.

        Expected format:
            **Title** [PRIORITY] (EFFORT)
            Description / rationale / action steps.
        """
        recommendations: list[Recommendation] = []
        if not text.strip():
            return recommendations

        priority_map: dict[str, Priority] = {
            "CRITICAL": Priority.CRITICAL,
            "HIGH": Priority.HIGH,
            "MEDIUM": Priority.MEDIUM,
            "LOW": Priority.LOW,
        }
        effort_map: dict[str, EffortLevel] = {
            "QUICK_WIN": EffortLevel.QUICK_WIN,
            "QUICK WIN": EffortLevel.QUICK_WIN,
            "SHORT_TERM": EffortLevel.SHORT_TERM,
            "SHORT TERM": EffortLevel.SHORT_TERM,
            "MEDIUM_TERM": EffortLevel.MEDIUM_TERM,
            "MEDIUM TERM": EffortLevel.MEDIUM_TERM,
            "LONG_TERM": EffortLevel.LONG_TERM,
            "LONG TERM": EffortLevel.LONG_TERM,
        }

        # Split into blocks: each recommendation starts with a bold title line.
        blocks = re.split(r"(?=\*{2}[^*]+\*{2}\s*\[)", text)

        for block in blocks:
            block = block.strip()
            if not block:
                continue

            # Try to parse the header line.
            header_re = re.compile(
                r"\*{2}(.+?)\*{2}\s*\[(\w+)\]\s*(?:\(([^)]+)\))?"
            )
            hm = header_re.search(block)
            if not hm:
                # Fallback: treat entire block as a medium-priority recommendation.
                clean = re.sub(r"^[-*\d.)\s]+", "", block.split("\n")[0]).strip()
                if len(clean) > 10:
                    recommendations.append(
                        Recommendation(
                            title=clean[:120],
                            description=block,
                        )
                    )
                continue

            title = hm.group(1).strip()
            raw_priority = hm.group(2).strip().upper()
            raw_effort = (hm.group(3) or "MEDIUM_TERM").strip().upper()

            priority = priority_map.get(raw_priority, Priority.MEDIUM)
            effort = effort_map.get(raw_effort, EffortLevel.MEDIUM_TERM)

            # Everything after the header line is the description body.
            body_start = hm.end()
            body = block[body_start:].strip()

            # Try to extract action steps (lines starting with a number or bullet
            # under an "Action Steps" sub-header).
            action_steps: list[str] = []
            step_re = re.compile(r"^\s*\d+[.)]\s*(.+)", re.MULTILINE)
            for step_match in step_re.finditer(body):
                action_steps.append(step_match.group(1).strip())

            recommendations.append(
                Recommendation(
                    title=title,
                    description=body,
                    priority=priority,
                    effort=effort,
                    action_steps=action_steps,
                )
            )

        return recommendations

    # -- KPI Parser -----------------------------------------------------------

    @staticmethod
    def _parse_kpis(text: str) -> list[KPI]:
        """Extract KPIs from the KPIS TO TRACK section.

        Expected format:
            - **KPI Name** | Current: value | Target: value | Frequency: value
        """
        kpis: list[KPI] = []
        if not text.strip():
            return kpis

        for line in text.splitlines():
            line = line.strip()
            if not line:
                continue

            # Try structured format first.
            kpi_re = re.compile(
                r"\*{0,2}([^|*]+?)\*{0,2}\s*\|\s*Current:\s*([^|]*?)"
                r"\s*\|\s*Target:\s*([^|]*?)\s*\|\s*Frequency:\s*(.*)",
                re.IGNORECASE,
            )
            m = kpi_re.search(line)
            if m:
                kpis.append(
                    KPI(
                        name=m.group(1).strip().lstrip("-").strip(),
                        current_value=m.group(2).strip(),
                        target_value=m.group(3).strip(),
                        frequency=m.group(4).strip().rstrip("."),
                    )
                )
            else:
                # Fallback: extract just the name from a bullet line.
                name_re = re.compile(r"[-*]\s*\*{0,2}(.+?)\*{0,2}\s*[-:|]")
                nm = name_re.match(line)
                if nm:
                    kpis.append(KPI(name=nm.group(1).strip()))
                elif line.startswith("-") or line.startswith("*"):
                    clean = re.sub(r"^[-*\s]+\*{0,2}", "", line).strip()
                    clean = re.sub(r"\*{0,2}$", "", clean).strip()
                    if clean:
                        kpis.append(KPI(name=clean))

        return kpis

    # -- Action Item Parser ---------------------------------------------------

    @staticmethod
    def _parse_action_items(text: str) -> list[ActionItem]:
        """Extract action items from the ACTION ITEMS section.

        Expected format:
            - [ ] **Action** [PRIORITY] -- Deadline
        """
        items: list[ActionItem] = []
        if not text.strip():
            return items

        priority_map: dict[str, Priority] = {
            "CRITICAL": Priority.CRITICAL,
            "HIGH": Priority.HIGH,
            "MEDIUM": Priority.MEDIUM,
            "LOW": Priority.LOW,
        }

        for line in text.splitlines():
            line = line.strip()
            if not line:
                continue

            # Full structured format.
            item_re = re.compile(
                r"[-*]?\s*\[[ x]?\]\s*\*{0,2}(.+?)\*{0,2}\s*"
                r"\[(\w+)\]\s*(?:[-—]+\s*(.*))?",
                re.IGNORECASE,
            )
            m = item_re.match(line)
            if m:
                action = m.group(1).strip()
                raw_priority = m.group(2).strip().upper()
                deadline = (m.group(3) or "").strip().rstrip(".")
                items.append(
                    ActionItem(
                        action=action,
                        priority=priority_map.get(raw_priority, Priority.MEDIUM),
                        deadline=deadline,
                    )
                )
            else:
                # Fallback: treat bullet line as a medium-priority item.
                clean = re.sub(r"^[-*\d.)\[\] x]+", "", line).strip()
                clean = re.sub(r"^\*{1,2}|\*{1,2}$", "", clean).strip()
                if len(clean) > 5:
                    items.append(
                        ActionItem(action=clean, priority=Priority.MEDIUM)
                    )

        return items

    # -- Follow-Up Questions Parser -------------------------------------------

    @staticmethod
    def _parse_follow_up_questions(text: str) -> list[str]:
        """Extract follow-up questions from a bulleted list."""
        questions: list[str] = []
        if not text.strip():
            return questions

        for line in text.splitlines():
            line = line.strip()
            if not line:
                continue
            clean = re.sub(r"^[-*\d.)\s]+", "", line).strip()
            if clean and len(clean) > 5:
                questions.append(clean)

        return questions

    # -- Skill-Enriched Run ---------------------------------------------------

    def run(
        self,
        business_profile: BusinessProfile,
        financial_profile: Optional[FinancialProfile] = None,
        prior_reports: Optional[dict[str, AgentReport]] = None,
    ) -> AgentReport:
        """Execute the agent with skill enrichment.

        Overrides ``BaseAgent.run`` to inject skill-produced deep dives into
        the analysis context, giving the final synthesis richer material to
        draw from.
        """
        context = self.format_business_context(business_profile)

        # -- Collect deep-dive analyses from each skill -----------------------
        logger.info("Running skills for %s...", business_profile.business_name)

        skill_outputs: dict[str, str] = {}
        skills = [
            ("Service/Product Mapping", self._service_product_mapper),
            ("Value Proposition Canvas", self._value_proposition_canvas),
            ("Business Model Canvas", self._business_model_canvas),
            ("Industry Classification", self._industry_classifier),
            ("Stakeholder Mapping", self._stakeholder_mapper),
        ]

        for label, skill in skills:
            logger.info("  Running skill: %s", label)
            try:
                result = self.call_skill(skill.get_prompt(context), context)
                skill_outputs[label] = result
            except Exception:
                logger.exception("  Skill '%s' failed; continuing without it.", label)
                skill_outputs[label] = f"[Skill '{label}' failed to produce output.]"

        # -- Build enriched analysis prompt -----------------------------------
        enrichment = self._format_skill_outputs(skill_outputs)

        system_prompt = self.get_system_prompt()
        analysis_prompt = self.get_analysis_prompt(
            business_profile, financial_profile, prior_reports
        )
        enriched_prompt = (
            f"{analysis_prompt}\n\n"
            f"SUPPLEMENTARY DEEP-DIVE ANALYSES (from specialist skills):\n"
            f"{enrichment}"
        )

        # -- Call the LLM for the final synthesis -----------------------------
        logger.info("Running final synthesis for %s...", business_profile.business_name)

        response = self.client.messages.create(
            model=self.model,
            max_tokens=8192,
            system=system_prompt,
            messages=[{"role": "user", "content": enriched_prompt}],
        )

        response_text = response.content[0].text
        self.report = self.parse_response(response_text, business_profile.business_name)
        return self.report

    @staticmethod
    def _format_skill_outputs(skill_outputs: dict[str, str]) -> str:
        """Combine skill outputs into a single enrichment block."""
        sections: list[str] = []
        for label, output in skill_outputs.items():
            sections.append(f"### {label}\n{output}")
        return "\n\n---\n\n".join(sections)
