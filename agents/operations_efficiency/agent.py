"""Operations & Efficiency Agent.

Analyzes operational workflows, identifies bottlenecks, audits the tool/software
stack, evaluates time allocation, assesses vendors, and surfaces automation
opportunities with ROI estimates.  Produces a scored Efficiency assessment and
prioritised improvement roadmap.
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


class OperationsEfficiencyAgent(BaseAgent):
    """Expert agent focused on operational optimization and efficiency gains."""

    name: str = "operations_efficiency"
    display_name: str = "Operations & Efficiency Agent"
    description: str = (
        "Analyzes operational workflows, tooling, time allocation, and vendor "
        "relationships to identify bottlenecks, redundancies, and automation "
        "opportunities that improve throughput and reduce cost."
    )
    requires_business_profile: bool = True
    requires_financial_profile: bool = True
    depends_on: list[str] = ["business_overview", "financial_health"]

    # ------------------------------------------------------------------ #
    #  Section markers used by parse_response
    # ------------------------------------------------------------------ #
    _SECTION_KEYS: list[str] = [
        "Workflow Analysis",
        "Bottleneck Identification",
        "Tool Stack Audit",
        "Time Allocation Analysis",
        "Vendor Assessment",
        "Automation Opportunities",
        "Efficiency Score",
    ]

    # ------------------------------------------------------------------ #
    #  Prompt construction
    # ------------------------------------------------------------------ #

    def get_system_prompt(self) -> str:
        """Return the system prompt defining this agent's role and expertise."""
        return """\
You are an elite Operations & Efficiency Consultant with deep expertise in:

- End-to-end operational workflow design and process mapping
- Bottleneck analysis, theory of constraints, and throughput optimisation
- Business process automation (BPA), RPA, and AI-assisted workflows
- Software/tool stack evaluation, integration architecture, and consolidation
- Time-and-motion analysis for knowledge-work teams
- Vendor management, procurement optimisation, and supplier risk assessment
- Lean methodology, Six Sigma, and continuous improvement frameworks
- Capacity planning, utilisation analysis, and resource levelling

Your approach is data-driven, pragmatic, and ROI-focused.  You quantify
waste in terms of hours lost, dollars spent, and opportunity cost.  Where
exact data is unavailable you clearly state your assumptions and provide
defensible estimates.

When making recommendations you always include:
- The specific operational problem being solved
- Expected efficiency gain (time saved, cost reduced, error rate lowered)
- Implementation effort and timeline
- Dependencies and risks
- Measurable KPIs to track improvement

You communicate in clear, jargon-free language appropriate for a business
owner who may not have an operations background, while still providing the
analytical depth a COO would expect."""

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

        # Prior reports (business_overview, financial_health)
        if prior_reports:
            parts.append("")
            parts.append(self.format_prior_reports_context(prior_reports))

        context_block = "\n".join(parts)

        return f"""\
Conduct a comprehensive Operations & Efficiency analysis for this business.
Use ALL available context -- business profile, financial data, and findings
from prior agents -- to ground your analysis in reality rather than generic
advice.

Produce your report using the EXACT section headers below (each prefixed
with `## `).  Within each section, use sub-headers, bullet lists, and
tables where they improve clarity.

## Workflow Analysis
Map the core operational workflows end-to-end for this business.  For each
workflow:
- Name and purpose of the workflow
- Steps involved (ordered)
- Estimated time per step and total cycle time
- Handoff points between people, systems, or departments
- Current level of automation (manual / semi-automated / fully automated)
- Pain points or known failure modes
Focus on the workflows that consume the most time or have the highest
impact on revenue and customer experience.

## Bottleneck Identification
For each workflow mapped above, identify:
- Specific bottlenecks, delays, and constraints
- Root causes (capacity, skill, tool, process, or information gaps)
- Quantified impact (hours lost per week/month, dollar cost, customer impact)
- Severity rating (Critical / High / Medium / Low)
- Current workarounds in use (if any)
- Whether the bottleneck is structural or situational

## Tool Stack Audit
Evaluate the business's software and tool ecosystem:
- Full inventory of tools/software in use (inferred from context)
- Purpose and category for each tool
- Estimated monthly/annual cost per tool
- Overlap or redundancy between tools
- Integration gaps (tools that should talk to each other but don't)
- Missing capabilities (needs not covered by current stack)
- Consolidation opportunities with cost savings estimates
- Security and reliability concerns
Present this as a structured table where possible.

## Time Allocation Analysis
Analyze how team time is distributed:
- Breakdown by activity category (delivery, admin, sales, meetings, etc.)
- Identification of time sinks and low-value activities
- Ratio of revenue-generating vs. non-revenue-generating work
- Comparison to industry benchmarks where applicable
- Specific activities that consume disproportionate time
- Recommendations for rebalancing time allocation

## Vendor Assessment
Assess the business's vendor and supplier relationships:
- List of key vendors/partners (inferred from context)
- Assessment of each on: cost, reliability, quality, responsiveness
- Contract and pricing optimisation opportunities
- Dependency risk (single points of failure)
- Alternative vendor options where relevant
- Relationship management improvement suggestions

## Automation Opportunities
Identify specific processes that are candidates for automation:
- Process name and current state
- Recommended automation approach (tool, platform, or method)
- Implementation complexity (Simple / Moderate / Complex)
- Estimated setup cost and time
- Expected ROI: time saved per week/month, cost reduction, error reduction
- Priority ranking based on impact-to-effort ratio
- Quick wins (implementable in under 2 weeks) vs. strategic initiatives
Present this as a prioritised roadmap.

## Efficiency Score
Provide an overall operational efficiency assessment:
- Overall Efficiency Score: X/100 with justification
- Sub-scores for:
  - Workflow maturity (process documentation, consistency, optimisation)
  - Tool effectiveness (right tools, well-integrated, cost-efficient)
  - Time utilisation (team time spent on high-value work)
  - Vendor management (cost-effective, low-risk, well-managed)
  - Automation maturity (level of automation vs. potential)
- Top 3 efficiency gains available (ranked by ROI)
- Comparison to typical businesses of similar size and industry
- 90-day efficiency improvement plan with milestones

---

After the sections above, also provide:

### Findings
List 5-10 key findings as structured items.  For each finding state:
- Type: strength | weakness | opportunity | threat | observation | gap | risk
- Title (concise)
- Description (1-3 sentences)
- Evidence or reasoning
- Business impact

### Recommendations
List 5-8 prioritised recommendations.  For each:
- Title
- Description
- Priority: critical | high | medium | low
- Effort: quick_win | short_term | medium_term | long_term
- Estimated impact (quantified where possible)
- Action steps (numbered)
- KPIs to measure success

### KPIs
List 5-8 operational KPIs this business should track, with:
- Name
- Current value (estimate from context or state "Unknown")
- Target value
- Measurement frequency (daily | weekly | monthly | quarterly)

### Executive Summary
A concise 3-5 paragraph executive summary covering the operational health
of the business, most critical issues, biggest opportunities, and
recommended priorities.

---

{context_block}
"""

    # ------------------------------------------------------------------ #
    #  Response parsing
    # ------------------------------------------------------------------ #

    def parse_response(self, response_text: str, business_name: str) -> AgentReport:
        """Parse the LLM response into a structured AgentReport."""
        report = AgentReport(
            agent_name=self.name,
            agent_display_name=self.display_name,
            business_name=business_name,
        )

        # --- Extract named sections ----------------------------------- #
        for section_name in self._SECTION_KEYS:
            content = self._extract_section(response_text, section_name)
            if content:
                report.sections[section_name] = content.strip()

        # --- Executive Summary ---------------------------------------- #
        exec_summary = self._extract_section(response_text, "Executive Summary")
        if exec_summary:
            report.executive_summary = exec_summary.strip()

        # --- Findings ------------------------------------------------- #
        findings_block = self._extract_section(response_text, "Findings")
        if findings_block:
            report.findings = self._parse_findings(findings_block)

        # --- Recommendations ------------------------------------------ #
        recs_block = self._extract_section(response_text, "Recommendations")
        if recs_block:
            report.recommendations = self._parse_recommendations(recs_block)

        # --- KPIs ----------------------------------------------------- #
        kpis_block = self._extract_section(response_text, "KPIs")
        if kpis_block:
            report.kpis = self._parse_kpis(kpis_block)

        # --- Action Items (derived from high-priority recommendations) - #
        for rec in report.recommendations:
            if rec.priority in (Priority.CRITICAL, Priority.HIGH):
                report.action_items.append(
                    ActionItem(
                        action=rec.title,
                        priority=rec.priority,
                        deadline=rec.timeline or self._effort_to_deadline(rec.effort),
                        owner="",
                    )
                )

        # --- Follow-up questions -------------------------------------- #
        followup_block = self._extract_section(response_text, "Follow-Up Questions")
        if followup_block:
            report.follow_up_questions = [
                line.strip().lstrip("- ").lstrip("0123456789.").strip()
                for line in followup_block.splitlines()
                if line.strip() and not line.strip().startswith("#")
            ]

        report.data_sources = [
            "Business Profile",
            "Financial Profile",
            "Business Overview Report",
            "Financial Health Report",
        ]

        return report

    # ------------------------------------------------------------------ #
    #  Private helpers
    # ------------------------------------------------------------------ #

    @staticmethod
    def _extract_section(text: str, section_name: str) -> Optional[str]:
        """Extract content between a ## header and the next ## header."""
        pattern = rf"##\s*{re.escape(section_name)}\s*\n(.*?)(?=\n##\s|\Z)"
        match = re.search(pattern, text, re.DOTALL)
        return match.group(1).strip() if match else None

    @staticmethod
    def _parse_findings(block: str) -> list[Finding]:
        """Parse a findings block into Finding objects."""
        findings: list[Finding] = []

        type_map = {
            "strength": FindingType.STRENGTH,
            "weakness": FindingType.WEAKNESS,
            "opportunity": FindingType.OPPORTUNITY,
            "threat": FindingType.THREAT,
            "observation": FindingType.OBSERVATION,
            "gap": FindingType.GAP,
            "risk": FindingType.RISK,
        }

        # Split on numbered items or bold markers
        items = re.split(r"\n(?=\d+\.\s|\*\*\d+|\-\s+\*\*)", block)
        for item in items:
            item = item.strip()
            if not item:
                continue

            finding_type = FindingType.OBSERVATION
            for key, ft in type_map.items():
                if re.search(rf"\b{key}\b", item, re.IGNORECASE):
                    finding_type = ft
                    break

            title_match = re.search(r"\*\*(.+?)\*\*", item)
            title = title_match.group(1) if title_match else item[:80]

            evidence = ""
            ev_match = re.search(
                r"(?:evidence|reasoning)[:\s]*(.+?)(?:\n|$)", item, re.IGNORECASE
            )
            if ev_match:
                evidence = ev_match.group(1).strip()

            impact = ""
            imp_match = re.search(
                r"(?:impact|business impact)[:\s]*(.+?)(?:\n|$)", item, re.IGNORECASE
            )
            if imp_match:
                impact = imp_match.group(1).strip()

            description_lines = []
            for line in item.splitlines():
                stripped = line.strip().lstrip("- ").lstrip("0123456789.").strip()
                if stripped and not any(
                    stripped.lower().startswith(k)
                    for k in ("type:", "evidence:", "reasoning:", "impact:", "business impact:")
                ):
                    if stripped != title:
                        description_lines.append(stripped)

            description = " ".join(description_lines) if description_lines else title

            findings.append(
                Finding(
                    finding_type=finding_type,
                    title=title,
                    description=description,
                    evidence=evidence,
                    impact=impact,
                )
            )

        return findings

    @staticmethod
    def _parse_recommendations(block: str) -> list[Recommendation]:
        """Parse a recommendations block into Recommendation objects."""
        recommendations: list[Recommendation] = []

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

        items = re.split(r"\n(?=\d+\.\s|\*\*\d+|\-\s+\*\*)", block)
        for item in items:
            item = item.strip()
            if not item:
                continue

            title_match = re.search(r"\*\*(.+?)\*\*", item)
            title = title_match.group(1) if title_match else item[:80]

            priority = Priority.MEDIUM
            for key, pv in priority_map.items():
                if re.search(rf"\b{key}\b", item, re.IGNORECASE):
                    priority = pv
                    break

            effort = EffortLevel.MEDIUM_TERM
            for key, ev in effort_map.items():
                if re.search(rf"\b{re.escape(key)}\b", item, re.IGNORECASE):
                    effort = ev
                    break

            desc_match = re.search(
                r"(?:description)[:\s]*(.+?)(?:\n|$)", item, re.IGNORECASE
            )
            description = desc_match.group(1).strip() if desc_match else ""
            if not description:
                lines = [
                    ln.strip()
                    for ln in item.splitlines()
                    if ln.strip() and not ln.strip().startswith("#")
                ]
                description = " ".join(lines[:3]) if lines else title

            impact_match = re.search(
                r"(?:estimated impact|impact)[:\s]*(.+?)(?:\n|$)", item, re.IGNORECASE
            )
            estimated_impact = impact_match.group(1).strip() if impact_match else ""

            action_steps: list[str] = []
            in_steps = False
            for line in item.splitlines():
                stripped = line.strip()
                if re.match(r"(?:action steps|steps)[:\s]*", stripped, re.IGNORECASE):
                    in_steps = True
                    continue
                if in_steps:
                    step = stripped.lstrip("- ").lstrip("0123456789.").strip()
                    if step:
                        action_steps.append(step)
                    if not stripped:
                        in_steps = False

            kpis: list[str] = []
            kpi_match = re.search(
                r"(?:kpis?|metrics?)[:\s]*(.+?)(?:\n\n|\n(?=\d+\.\s)|\Z)",
                item,
                re.IGNORECASE | re.DOTALL,
            )
            if kpi_match:
                for line in kpi_match.group(1).splitlines():
                    kpi = line.strip().lstrip("- ").strip()
                    if kpi:
                        kpis.append(kpi)

            recommendations.append(
                Recommendation(
                    title=title,
                    description=description,
                    priority=priority,
                    effort=effort,
                    estimated_impact=estimated_impact,
                    action_steps=action_steps,
                    kpis=kpis,
                )
            )

        return recommendations

    @staticmethod
    def _parse_kpis(block: str) -> list[KPI]:
        """Parse a KPIs block into KPI objects."""
        kpis: list[KPI] = []

        items = re.split(r"\n(?=\d+\.\s|\*\*\d+|\-\s+\*\*)", block)
        for item in items:
            item = item.strip()
            if not item:
                continue

            name_match = re.search(r"\*\*(.+?)\*\*", item)
            name = name_match.group(1) if name_match else item.split("\n")[0][:60]

            current = ""
            cur_match = re.search(
                r"current\s*(?:value)?[:\s]*(.+?)(?:\n|$)", item, re.IGNORECASE
            )
            if cur_match:
                current = cur_match.group(1).strip()

            target = ""
            tgt_match = re.search(
                r"target\s*(?:value)?[:\s]*(.+?)(?:\n|$)", item, re.IGNORECASE
            )
            if tgt_match:
                target = tgt_match.group(1).strip()

            frequency = "monthly"
            freq_match = re.search(
                r"(?:frequency|cadence|measured?)[:\s]*(.+?)(?:\n|$)",
                item,
                re.IGNORECASE,
            )
            if freq_match:
                frequency = freq_match.group(1).strip().lower()

            kpis.append(
                KPI(
                    name=name,
                    current_value=current,
                    target_value=target,
                    frequency=frequency,
                )
            )

        return kpis

    @staticmethod
    def _effort_to_deadline(effort: EffortLevel) -> str:
        """Convert an effort level to a human-readable deadline string."""
        return {
            EffortLevel.QUICK_WIN: "Within 1 week",
            EffortLevel.SHORT_TERM: "Within 1 month",
            EffortLevel.MEDIUM_TERM: "Within 3 months",
            EffortLevel.LONG_TERM: "Within 6 months",
        }.get(effort, "Within 3 months")
