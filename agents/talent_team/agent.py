"""Talent & Team Agent.

Analyzes organizational structure, team composition, skills alignment,
delegation patterns, capacity utilization, compensation positioning, and
training needs to produce actionable talent-strategy recommendations.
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


class TalentTeamAgent(BaseAgent):
    """Expert agent for organizational development and HR strategy."""

    name: str = "talent_team"
    display_name: str = "Talent & Team Agent"
    description: str = (
        "Analyzes organizational structure, role clarity, skills gaps, "
        "capacity utilization, delegation patterns, compensation benchmarking, "
        "and training needs to optimize the people side of the business."
    )
    requires_business_profile: bool = True
    requires_financial_profile: bool = True
    depends_on: list[str] = ["business_overview", "financial_health"]

    # ------------------------------------------------------------------ #
    #  Section markers used in the LLM response for parsing
    # ------------------------------------------------------------------ #
    SECTION_MARKERS: list[str] = [
        "ORG_STRUCTURE_ANALYSIS",
        "ROLE_CLARITY_AUDIT",
        "SKILLS_GAP_ASSESSMENT",
        "CAPACITY_ANALYSIS",
        "DELEGATION_ANALYSIS",
        "COMPENSATION_BENCHMARK",
        "TRAINING_ROADMAP",
    ]

    SECTION_DISPLAY_NAMES: dict[str, str] = {
        "ORG_STRUCTURE_ANALYSIS": "Org Structure Analysis",
        "ROLE_CLARITY_AUDIT": "Role Clarity Audit",
        "SKILLS_GAP_ASSESSMENT": "Skills Gap Assessment",
        "CAPACITY_ANALYSIS": "Capacity Analysis",
        "DELEGATION_ANALYSIS": "Delegation Analysis",
        "COMPENSATION_BENCHMARK": "Compensation Benchmark",
        "TRAINING_ROADMAP": "Training Roadmap",
    }

    # ------------------------------------------------------------------ #
    #  Prompts
    # ------------------------------------------------------------------ #

    def get_system_prompt(self) -> str:
        """Return the system prompt defining expertise and persona."""
        return """\
You are a senior organizational-development and HR-strategy consultant with
deep expertise in:

- Organizational design and reporting-structure optimization
- Role definition, job architecture, and accountability mapping
- Workforce planning and skills-gap analysis
- Workload distribution, capacity planning, and burnout prevention
- Founder/owner delegation maturity frameworks
- Total-compensation benchmarking, retention-risk modeling, and pay-equity
- Learning & development roadmap design and competency-based training plans

You advise small-to-mid-size businesses (1 to 500 employees) across industries.
Your recommendations must be practical, prioritized, and grounded in the data
provided. Where data is incomplete, state your assumptions clearly and flag
what additional information would strengthen the analysis.

Always structure output using the section markers provided so the response can
be parsed programmatically. Use concrete, specific language -- avoid generic
platitudes. Quantify whenever possible."""

    def get_analysis_prompt(
        self,
        business_profile: BusinessProfile,
        financial_profile: Optional[FinancialProfile] = None,
        prior_reports: Optional[dict[str, AgentReport]] = None,
    ) -> str:
        """Build the full analysis prompt with all available context."""
        parts: list[str] = []

        # Business context
        parts.append("BUSINESS CONTEXT:")
        parts.append(self.format_business_context(business_profile))

        # Financial context
        if financial_profile:
            parts.append("")
            parts.append(self.format_financial_context(financial_profile))

        # Prior reports
        if prior_reports:
            parts.append("")
            parts.append(self.format_prior_reports_context(prior_reports))

        context_block = "\n".join(parts)

        return f"""\
Perform a comprehensive Talent & Team analysis for the business described
below. Cover every section listed and use the exact section markers shown so
the output can be parsed.

---

{context_block}

---

Produce your analysis in the following sections. Start each section with the
marker shown (e.g., ``## ORG_STRUCTURE_ANALYSIS``).

## ORG_STRUCTURE_ANALYSIS
Map the current (or inferred) organizational chart. Identify:
- Reporting lines and span of control for each manager/leader.
- Whether the structure is flat, hierarchical, matrix, or hybrid.
- Structural bottlenecks or single points of failure.
- Recommendations for structural improvements as the company scales.

## ROLE_CLARITY_AUDIT
For every known role or team member:
- Assess whether responsibilities are clearly defined and non-overlapping.
- Identify role ambiguity, conflicting mandates, or accountability gaps.
- Flag roles that are too broad ("wearing too many hats") or too narrow.
- Suggest revised role definitions where appropriate.

## SKILLS_GAP_ASSESSMENT
Compare the team's current capabilities against what the business needs now
and in the next 12-24 months:
- List critical skills the business requires.
- Map which existing team members cover each skill.
- Highlight gaps with severity (critical / high / medium / low).
- Recommend whether to hire, train, or outsource for each gap.

## CAPACITY_ANALYSIS
Evaluate workload distribution across the team:
- Identify who is overloaded and who is underutilized (with evidence).
- Estimate capacity headroom or deficit per role/person.
- Highlight burnout risks.
- Recommend rebalancing actions.

## DELEGATION_ANALYSIS
Focus on the owner(s)/founder(s):
- List tasks the owner is doing that should be delegated.
- Categorize by delegation urgency: immediate, short-term, long-term.
- Identify who on the current team could absorb each task (or if a new
  hire is needed).
- Provide a phased delegation roadmap.

## COMPENSATION_BENCHMARK
Assess compensation positioning relative to market:
- For each role, estimate market-rate range (low / mid / high) for the
  relevant geography and industry.
- Flag roles at retention risk due to below-market pay.
- Identify overpayment relative to scope/output.
- Suggest a compensation philosophy aligned with business stage and
  financial capacity.

## TRAINING_ROADMAP
Build a prioritized development plan:
- Per role or person, list the top 1-3 development needs.
- Recommend specific training formats (course, mentorship, certification,
  on-the-job project, etc.).
- Estimate time and cost investment.
- Tie each training initiative to a business outcome or KPI.

---

After the seven sections, provide:

## EXECUTIVE_SUMMARY
A concise 3-5 paragraph executive summary of the most important talent and
team findings, risks, and recommendations.

## FINDINGS
A structured list of findings. For each finding provide:
- Type: strength | weakness | opportunity | threat | observation | gap | risk
- Title: short descriptive title
- Description: 1-2 sentence explanation
- Evidence: supporting data or reasoning
- Impact: business impact if unaddressed

## RECOMMENDATIONS
A structured list of actionable recommendations. For each:
- Title
- Description
- Rationale
- Priority: critical | high | medium | low
- Effort: quick_win | short_term | medium_term | long_term
- Estimated Impact
- Action Steps (numbered)
- KPIs to track

## KPIS
Key performance indicators the business should track:
- KPI Name
- Current Value (if determinable, otherwise "Unknown")
- Target Value
- Measurement Frequency

## ACTION_ITEMS
Immediate action items with owner, deadline, and priority.

## FOLLOW_UP_QUESTIONS
Questions whose answers would improve this analysis."""

    # ------------------------------------------------------------------ #
    #  Response parsing
    # ------------------------------------------------------------------ #

    def parse_response(self, response_text: str, business_name: str) -> AgentReport:
        """Parse the LLM response into a structured ``AgentReport``."""
        report = AgentReport(
            agent_name=self.name,
            agent_display_name=self.display_name,
            business_name=business_name,
        )

        # --- Extract named sections ----------------------------------- #
        for marker in self.SECTION_MARKERS:
            content = self._extract_section(response_text, marker)
            if content:
                display = self.SECTION_DISPLAY_NAMES.get(marker, marker)
                report.sections[display] = content.strip()

        # --- Executive summary ---------------------------------------- #
        exec_summary = self._extract_section(response_text, "EXECUTIVE_SUMMARY")
        if exec_summary:
            report.executive_summary = exec_summary.strip()

        # --- Findings ------------------------------------------------- #
        findings_text = self._extract_section(response_text, "FINDINGS")
        if findings_text:
            report.findings = self._parse_findings(findings_text)

        # --- Recommendations ------------------------------------------ #
        recs_text = self._extract_section(response_text, "RECOMMENDATIONS")
        if recs_text:
            report.recommendations = self._parse_recommendations(recs_text)

        # --- KPIs ----------------------------------------------------- #
        kpis_text = self._extract_section(response_text, "KPIS")
        if kpis_text:
            report.kpis = self._parse_kpis(kpis_text)

        # --- Action Items --------------------------------------------- #
        actions_text = self._extract_section(response_text, "ACTION_ITEMS")
        if actions_text:
            report.action_items = self._parse_action_items(actions_text)

        # --- Follow-up questions -------------------------------------- #
        fq_text = self._extract_section(response_text, "FOLLOW_UP_QUESTIONS")
        if fq_text:
            report.follow_up_questions = self._parse_follow_up_questions(fq_text)

        return report

    # ------------------------------------------------------------------ #
    #  Private helpers
    # ------------------------------------------------------------------ #

    @staticmethod
    def _extract_section(text: str, marker: str) -> Optional[str]:
        """Extract content between ``## MARKER`` and the next ``## ``."""
        pattern = rf"##\s*{re.escape(marker)}\b.*?\n(.*?)(?=\n##\s|\Z)"
        match = re.search(pattern, text, re.DOTALL)
        return match.group(1).strip() if match else None

    @staticmethod
    def _parse_findings(text: str) -> list[Finding]:
        """Parse a findings block into ``Finding`` objects."""
        findings: list[Finding] = []
        # Split on numbered items or bullet-style blocks
        blocks = re.split(r"\n(?=\d+\.\s|\-\s\*\*)", text)
        for block in blocks:
            block = block.strip()
            if not block:
                continue

            finding_type = FindingType.OBSERVATION
            for ft in FindingType:
                if ft.value.lower() in block.lower()[:120]:
                    finding_type = ft
                    break

            title_match = re.search(
                r"(?:Title|title):\s*(.+?)(?:\n|$)", block
            )
            desc_match = re.search(
                r"(?:Description|description):\s*(.+?)(?:\n|$)", block
            )
            evidence_match = re.search(
                r"(?:Evidence|evidence):\s*(.+?)(?:\n|$)", block
            )
            impact_match = re.search(
                r"(?:Impact|impact):\s*(.+?)(?:\n|$)", block
            )

            title = title_match.group(1).strip() if title_match else block[:80]
            description = desc_match.group(1).strip() if desc_match else block

            findings.append(
                Finding(
                    finding_type=finding_type,
                    title=title,
                    description=description,
                    evidence=(
                        evidence_match.group(1).strip() if evidence_match else ""
                    ),
                    impact=impact_match.group(1).strip() if impact_match else "",
                )
            )
        return findings

    @staticmethod
    def _parse_recommendations(text: str) -> list[Recommendation]:
        """Parse a recommendations block into ``Recommendation`` objects."""
        recommendations: list[Recommendation] = []
        blocks = re.split(r"\n(?=\d+\.\s|\-\s\*\*)", text)
        for block in blocks:
            block = block.strip()
            if not block:
                continue

            title_match = re.search(
                r"(?:Title|title):\s*(.+?)(?:\n|$)", block
            )
            desc_match = re.search(
                r"(?:Description|description):\s*(.+?)(?:\n|$)", block
            )
            rationale_match = re.search(
                r"(?:Rationale|rationale):\s*(.+?)(?:\n|$)", block
            )
            impact_match = re.search(
                r"(?:Estimated Impact|estimated impact|Impact|impact):\s*(.+?)(?:\n|$)",
                block,
            )

            # Priority
            priority = Priority.MEDIUM
            priority_match = re.search(
                r"(?:Priority|priority):\s*(\w+)", block
            )
            if priority_match:
                raw = priority_match.group(1).strip().lower()
                for p in Priority:
                    if p.value == raw:
                        priority = p
                        break

            # Effort
            effort = EffortLevel.MEDIUM_TERM
            effort_match = re.search(
                r"(?:Effort|effort):\s*([\w_]+)", block
            )
            if effort_match:
                raw = effort_match.group(1).strip().lower()
                for e in EffortLevel:
                    if e.value == raw:
                        effort = e
                        break

            # Action steps
            action_steps: list[str] = []
            steps_match = re.search(
                r"(?:Action Steps|action steps|Steps):\s*\n((?:\s*\d+\..+\n?)+)",
                block,
            )
            if steps_match:
                action_steps = [
                    s.strip().lstrip("0123456789.) ")
                    for s in steps_match.group(1).strip().split("\n")
                    if s.strip()
                ]

            # KPIs
            kpis: list[str] = []
            kpi_match = re.search(
                r"(?:KPIs?|kpis?)(?:\s*to\s*track)?:\s*(.+?)(?:\n\n|\n(?=\d+\.)|\Z)",
                block,
                re.DOTALL,
            )
            if kpi_match:
                kpi_raw = kpi_match.group(1).strip()
                kpis = [
                    k.strip().lstrip("- ")
                    for k in re.split(r"[,;\n]", kpi_raw)
                    if k.strip()
                ]

            title = title_match.group(1).strip() if title_match else block[:80]
            description = desc_match.group(1).strip() if desc_match else block

            recommendations.append(
                Recommendation(
                    title=title,
                    description=description,
                    rationale=(
                        rationale_match.group(1).strip() if rationale_match else ""
                    ),
                    priority=priority,
                    effort=effort,
                    estimated_impact=(
                        impact_match.group(1).strip() if impact_match else ""
                    ),
                    action_steps=action_steps,
                    kpis=kpis,
                )
            )
        return recommendations

    @staticmethod
    def _parse_kpis(text: str) -> list[KPI]:
        """Parse a KPIs block into ``KPI`` objects."""
        kpis: list[KPI] = []
        blocks = re.split(r"\n(?=\d+\.\s|\-\s)", text)
        for block in blocks:
            block = block.strip()
            if not block:
                continue
            name_match = re.search(
                r"(?:KPI Name|Name|name):\s*(.+?)(?:\n|$)", block
            )
            current_match = re.search(
                r"(?:Current Value|current value|Current):\s*(.+?)(?:\n|$)", block
            )
            target_match = re.search(
                r"(?:Target Value|target value|Target):\s*(.+?)(?:\n|$)", block
            )
            freq_match = re.search(
                r"(?:Measurement Frequency|Frequency|frequency):\s*(.+?)(?:\n|$)",
                block,
            )

            name = name_match.group(1).strip() if name_match else block[:60]
            kpis.append(
                KPI(
                    name=name,
                    current_value=(
                        current_match.group(1).strip() if current_match else ""
                    ),
                    target_value=(
                        target_match.group(1).strip() if target_match else ""
                    ),
                    frequency=(
                        freq_match.group(1).strip() if freq_match else ""
                    ),
                )
            )
        return kpis

    @staticmethod
    def _parse_action_items(text: str) -> list[ActionItem]:
        """Parse an action-items block into ``ActionItem`` objects."""
        items: list[ActionItem] = []
        blocks = re.split(r"\n(?=\d+\.\s|\-\s)", text)
        for block in blocks:
            block = block.strip()
            if not block:
                continue

            action_match = re.search(
                r"(?:Action|action|Task|task):\s*(.+?)(?:\n|$)", block
            )
            owner_match = re.search(
                r"(?:Owner|owner|Assigned):\s*(.+?)(?:\n|$)", block
            )
            deadline_match = re.search(
                r"(?:Deadline|deadline|Due|due):\s*(.+?)(?:\n|$)", block
            )
            priority_match = re.search(
                r"(?:Priority|priority):\s*(\w+)", block
            )

            priority = Priority.MEDIUM
            if priority_match:
                raw = priority_match.group(1).strip().lower()
                for p in Priority:
                    if p.value == raw:
                        priority = p
                        break

            action = (
                action_match.group(1).strip()
                if action_match
                else block.lstrip("0123456789-.) ").split("\n")[0]
            )

            items.append(
                ActionItem(
                    action=action,
                    owner=owner_match.group(1).strip() if owner_match else "",
                    deadline=(
                        deadline_match.group(1).strip() if deadline_match else ""
                    ),
                    priority=priority,
                )
            )
        return items

    @staticmethod
    def _parse_follow_up_questions(text: str) -> list[str]:
        """Parse follow-up questions into a list of strings."""
        questions: list[str] = []
        for line in text.split("\n"):
            line = line.strip().lstrip("0123456789-.) ")
            if line and len(line) > 5:
                questions.append(line)
        return questions
