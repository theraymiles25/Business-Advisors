"""SOP (Standard Operating Procedures) Agent.

Analyzes business offerings and operations to produce comprehensive standard
operating procedures, quality checkpoints, role assignments, and training
integration plans. Prioritizes processes by financial impact and cost of failure.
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


class SOPAgent(BaseAgent):
    """Agent that builds standard operating procedures for every core process."""

    name: str = "sop"
    display_name: str = "SOP Agent"
    description: str = (
        "Creates standard operating procedures for every core business process, "
        "prioritized by financial impact and operational risk."
    )
    requires_business_profile: bool = True
    requires_financial_profile: bool = True
    depends_on: list[str] = ["business_overview", "financial_health"]

    # ------------------------------------------------------------------
    # Section markers used to parse the LLM response
    # ------------------------------------------------------------------
    SECTION_MARKERS: list[str] = [
        "PROCESS_INVENTORY",
        "PRIORITY_ASSESSMENT",
        "SOP_DRAFTS",
        "QUALITY_CHECKPOINTS",
        "ROLE_ASSIGNMENTS",
        "TRAINING_INTEGRATION",
    ]

    # ------------------------------------------------------------------
    # Prompts
    # ------------------------------------------------------------------
    def get_system_prompt(self) -> str:
        """Return the system prompt defining the SOP Agent's expertise."""
        return """\
You are a world-class operations consultant and process documentation expert \
embedded inside the Business Advisors platform. Your specializations include:

- **Process documentation & design**: You know how to take complex, messy \
real-world workflows and distill them into clear, repeatable standard \
operating procedures that any team member can follow.
- **Operational excellence**: You draw on methodologies such as Lean, Six \
Sigma, ISO 9001, and Toyota Production System principles to eliminate waste, \
reduce variation, and build quality into every step.
- **Task decomposition**: You can recursively break any service or task into \
granular levels -- from high-level process down to individual actions -- so \
nothing is left ambiguous.
- **Quality management**: You embed verification checkpoints, approval \
gates, and measurable quality criteria into every procedure.
- **Role clarity**: You assign clear ownership (RACI) to every step, \
identify handoff points, and flag single-points-of-failure.
- **Training & onboarding**: You convert documented procedures into \
actionable training materials and checklists that accelerate new-hire \
productivity.
- **Financial impact analysis**: You prioritize process documentation by \
the cost of failure -- processes where errors are most expensive or most \
likely get documented first.

When producing SOPs you always use a consistent, professional structure: \
Purpose, Scope, Definitions, Responsibilities, Procedure Steps (with \
numbered sub-steps), Exceptions & Edge Cases, Related Documents, and \
Revision History placeholders.

You communicate in clear, direct language. You use concrete examples \
drawn from the specific business context rather than generic boilerplate."""

    def get_analysis_prompt(
        self,
        business_profile: BusinessProfile,
        financial_profile: Optional[FinancialProfile] = None,
        prior_reports: Optional[dict[str, AgentReport]] = None,
    ) -> str:
        """Build the analysis prompt with full business context."""
        context_parts: list[str] = []

        # Business context
        context_parts.append(self.format_business_context(business_profile))

        # Financial context
        if financial_profile:
            context_parts.append(self.format_financial_context(financial_profile))

        # Prior agent findings (business_overview, financial_health)
        if prior_reports:
            context_parts.append(self.format_prior_reports_context(prior_reports))

        full_context = "\n\n".join(context_parts)

        # Build the offerings list for explicit enumeration in the prompt
        offerings_block = ""
        if business_profile.offerings:
            lines = []
            for idx, o in enumerate(business_profile.offerings, 1):
                lines.append(
                    f"  {idx}. {o.name} ({o.offering_type.value}) -- {o.description}"
                )
            offerings_block = "\n".join(lines)
        else:
            offerings_block = "  (No offerings explicitly listed -- infer from context.)"

        key_processes_block = ""
        if business_profile.key_processes:
            lines = [f"  - {p}" for p in business_profile.key_processes]
            key_processes_block = "\n".join(lines)
        else:
            key_processes_block = "  (No key processes listed -- infer from context.)"

        return f"""\
Using the business and financial context below, produce a comprehensive \
Standard Operating Procedures analysis. Your output MUST contain the \
following six sections, each introduced by its marker on its own line \
exactly as shown.

## PROCESS_INVENTORY
Enumerate every core process this business executes to deliver its offerings \
and run day-to-day operations. For each process, provide:
- Process name
- Category (Service Delivery | Sales | Onboarding | Support | Admin | Finance | HR | Marketing)
- Brief description (1-2 sentences)
- Frequency (per-project, daily, weekly, monthly, as-needed)
- Current documentation status (inferred: documented / partially documented / undocumented)

Cover ALL offerings:
{offerings_block}

And these known key processes:
{key_processes_block}

## PRIORITY_ASSESSMENT
Rank the processes identified above by documentation priority. For each, assess:
- **Financial impact of failure** (high / medium / low) -- what does it cost \
the business when this process goes wrong?
- **Frequency of execution** -- processes run daily matter more than annual ones.
- **Complexity & error-proneness** -- multi-step, multi-person processes need \
SOPs more than simple tasks.
- **Customer-facing vs internal** -- customer-facing failures damage reputation.
- **Key-person dependency** -- if only one person knows how, it is urgent.
Produce a prioritized list with a brief justification for the top 5.

## SOP_DRAFTS
For the **top 3 highest-priority processes**, produce a full SOP draft \
using this structure:
1. **Purpose** -- why this SOP exists.
2. **Scope** -- what it covers and what is excluded.
3. **Definitions** -- key terms.
4. **Responsibilities** -- who owns what (use role titles, not names).
5. **Procedure** -- numbered steps with sub-steps. Be granular enough \
that a new hire could follow them.
6. **Exceptions & Edge Cases** -- what to do when the normal flow breaks.
7. **Quality Checkpoints** -- where to pause and verify before continuing.
8. **Related Documents** -- references to other SOPs, templates, or tools.
9. **Revision History** -- placeholder table (Version | Date | Author | Changes).

For the remaining processes, provide a brief SOP outline (Purpose + \
high-level steps) that can be expanded later.

## QUALITY_CHECKPOINTS
Across ALL identified processes, define a consolidated quality checkpoint \
framework:
- Checkpoint name
- Which process(es) it applies to
- What is being verified
- Acceptance criteria (measurable where possible)
- Who is responsible for the check
- What happens on failure (rework, escalation, etc.)

## ROLE_ASSIGNMENTS
Map every SOP step to a role using a RACI-style matrix:
- **R** (Responsible) -- who does the work
- **A** (Accountable) -- who signs off
- **C** (Consulted) -- who provides input
- **I** (Informed) -- who needs to know

Identify:
- Critical handoff points between roles
- Single-points-of-failure (steps where only one person can execute)
- Cross-training opportunities

## TRAINING_INTEGRATION
For each SOP drafted above, produce a training integration plan:
- Onboarding checklist items derived from the SOP
- Skill prerequisites
- Suggested training format (shadowing, classroom, self-paced, video, etc.)
- Estimated time to competency
- Assessment method (quiz, observed task completion, certification, etc.)
- Refresher cadence (quarterly, annually, after major process change)

---

BUSINESS & FINANCIAL CONTEXT:
{full_context}
"""

    # ------------------------------------------------------------------
    # Response parsing
    # ------------------------------------------------------------------
    def parse_response(self, response_text: str, business_name: str) -> AgentReport:
        """Parse the structured LLM response into an AgentReport."""
        sections = self._extract_sections(response_text)

        findings = self._extract_findings(sections)
        recommendations = self._extract_recommendations(sections)
        kpis = self._build_kpis()
        action_items = self._build_action_items(sections)
        executive_summary = self._build_executive_summary(sections)

        return AgentReport(
            agent_name=self.name,
            agent_display_name=self.display_name,
            business_name=business_name,
            executive_summary=executive_summary,
            findings=findings,
            recommendations=recommendations,
            kpis=kpis,
            action_items=action_items,
            sections={
                "Process Inventory": sections.get("PROCESS_INVENTORY", ""),
                "Priority Assessment": sections.get("PRIORITY_ASSESSMENT", ""),
                "SOP Drafts": sections.get("SOP_DRAFTS", ""),
                "Quality Checkpoints": sections.get("QUALITY_CHECKPOINTS", ""),
                "Role Assignments": sections.get("ROLE_ASSIGNMENTS", ""),
                "Training Integration": sections.get("TRAINING_INTEGRATION", ""),
            },
            data_sources=[
                "Business Profile",
                "Financial Profile",
                "Business Overview Report",
                "Financial Health Report",
            ],
            confidence_notes=(
                "SOP drafts are based on inferred processes from the business profile "
                "and prior agent reports. On-site observation and stakeholder interviews "
                "would improve accuracy."
            ),
            follow_up_questions=[
                "Which processes currently cause the most rework or customer complaints?",
                "Are there any existing SOPs or documentation we should incorporate?",
                "Who are the subject-matter experts for each core process?",
                "What tools or software are used at each step of service delivery?",
                "How are new employees currently trained on these processes?",
            ],
        )

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------
    def _extract_sections(self, text: str) -> dict[str, str]:
        """Split the response on ## SECTION_NAME markers."""
        sections: dict[str, str] = {}
        marker_pattern = "|".join(self.SECTION_MARKERS)
        pattern = rf"##\s*({marker_pattern})\s*\n"
        splits = re.split(pattern, text)

        # splits alternates between non-matching text and captured group names
        # Index 0 is text before the first marker (preamble), then pairs of
        # (marker_name, content) follow.
        idx = 1
        while idx < len(splits) - 1:
            marker = splits[idx].strip()
            content = splits[idx + 1].strip()
            sections[marker] = content
            idx += 2

        return sections

    def _extract_findings(self, sections: dict[str, str]) -> list[Finding]:
        """Derive structured findings from the parsed sections."""
        findings: list[Finding] = []

        # From PRIORITY_ASSESSMENT -- processes with high financial impact
        priority_text = sections.get("PRIORITY_ASSESSMENT", "")
        if priority_text:
            findings.append(
                Finding(
                    finding_type=FindingType.OBSERVATION,
                    title="Process Documentation Priorities Identified",
                    description=(
                        "A priority assessment of all core processes has been completed, "
                        "ranking each by financial impact of failure, execution frequency, "
                        "complexity, customer exposure, and key-person dependency."
                    ),
                    evidence="See Priority Assessment section for full ranking.",
                    impact="Enables targeted SOP development starting with highest-risk processes.",
                )
            )

        # From QUALITY_CHECKPOINTS -- gaps
        qc_text = sections.get("QUALITY_CHECKPOINTS", "")
        if qc_text:
            findings.append(
                Finding(
                    finding_type=FindingType.GAP,
                    title="Quality Checkpoint Framework Needed",
                    description=(
                        "A formal quality checkpoint framework has been designed. "
                        "Implementation of these checkpoints will reduce error rates "
                        "and catch issues before they reach customers."
                    ),
                    evidence="See Quality Checkpoints section for detailed framework.",
                    impact="Reduces cost of rework and improves customer satisfaction.",
                )
            )

        # From ROLE_ASSIGNMENTS -- key-person risks
        role_text = sections.get("ROLE_ASSIGNMENTS", "")
        if role_text:
            if re.search(r"single.?point.?of.?failure", role_text, re.IGNORECASE):
                findings.append(
                    Finding(
                        finding_type=FindingType.RISK,
                        title="Single-Points-of-Failure Identified in Process Ownership",
                        description=(
                            "One or more critical process steps depend on a single person. "
                            "If that person is unavailable, the process stalls."
                        ),
                        evidence="See Role Assignments section for details.",
                        impact=(
                            "Business continuity risk; potential revenue loss and customer "
                            "impact during absences."
                        ),
                    )
                )

        # From PROCESS_INVENTORY -- undocumented processes
        inventory_text = sections.get("PROCESS_INVENTORY", "")
        if inventory_text and re.search(r"undocumented", inventory_text, re.IGNORECASE):
            findings.append(
                Finding(
                    finding_type=FindingType.WEAKNESS,
                    title="Undocumented Core Processes Detected",
                    description=(
                        "Multiple core business processes lack formal documentation, "
                        "increasing the risk of inconsistent execution and making "
                        "onboarding slower."
                    ),
                    evidence="See Process Inventory for documentation status of each process.",
                    impact=(
                        "Increased training time, higher error rates, and difficulty "
                        "scaling the team."
                    ),
                )
            )

        # From TRAINING_INTEGRATION -- opportunity
        training_text = sections.get("TRAINING_INTEGRATION", "")
        if training_text:
            findings.append(
                Finding(
                    finding_type=FindingType.OPPORTUNITY,
                    title="SOP-Driven Training Program Can Accelerate Onboarding",
                    description=(
                        "Converting SOPs into structured training materials can "
                        "significantly reduce time-to-competency for new hires and "
                        "create a self-reinforcing documentation culture."
                    ),
                    evidence="See Training Integration section for detailed plans.",
                    impact="Faster onboarding, reduced management overhead, consistent quality.",
                )
            )

        return findings

    def _extract_recommendations(self, sections: dict[str, str]) -> list[Recommendation]:
        """Build actionable recommendations from the analysis."""
        recommendations: list[Recommendation] = []

        recommendations.append(
            Recommendation(
                title="Implement Top-Priority SOPs Immediately",
                description=(
                    "Adopt the top 3 SOP drafts produced in this report. Assign an "
                    "owner to each, conduct a walkthrough with the team, and begin "
                    "using them in daily operations within the next two weeks."
                ),
                rationale=(
                    "The highest-priority processes carry the greatest financial risk "
                    "when executed inconsistently. Documenting them first maximizes ROI."
                ),
                priority=Priority.HIGH,
                effort=EffortLevel.SHORT_TERM,
                estimated_impact="Reduced error rates and rework costs within 30 days.",
                action_steps=[
                    "Review each SOP draft with the process owner and subject-matter experts.",
                    "Incorporate feedback and finalize the SOPs.",
                    "Distribute to all relevant team members.",
                    "Conduct a brief training walkthrough for each SOP.",
                    "Set a 30-day review date to capture needed revisions.",
                ],
                kpis=[
                    "SOP adoption rate",
                    "Error rate per process",
                    "Time to complete process",
                ],
            )
        )

        recommendations.append(
            Recommendation(
                title="Establish a Quality Checkpoint Cadence",
                description=(
                    "Integrate the quality checkpoints defined in this report into "
                    "existing workflows. Assign checkpoint owners and create simple "
                    "pass/fail tracking."
                ),
                rationale=(
                    "Quality checkpoints catch errors before they compound or reach "
                    "customers, reducing costly rework and reputation damage."
                ),
                priority=Priority.HIGH,
                effort=EffortLevel.SHORT_TERM,
                estimated_impact="Measurable reduction in defects and customer complaints.",
                action_steps=[
                    "Map each checkpoint to the relevant step in the SOP.",
                    "Create a simple tracking sheet or integrate into existing project tools.",
                    "Train checkpoint owners on acceptance criteria.",
                    "Review checkpoint data weekly for the first month.",
                ],
                kpis=[
                    "Checkpoint pass rate",
                    "Defects caught at checkpoint vs. caught by customer",
                    "Average rework time",
                ],
            )
        )

        recommendations.append(
            Recommendation(
                title="Eliminate Single-Points-of-Failure Through Cross-Training",
                description=(
                    "For every process step identified as having a single responsible "
                    "person, train at least one backup. Use the SOPs as the training "
                    "curriculum."
                ),
                rationale=(
                    "Key-person dependencies are a business continuity risk. "
                    "Cross-training uses the newly created SOPs as ready-made materials."
                ),
                priority=Priority.MEDIUM,
                effort=EffortLevel.MEDIUM_TERM,
                estimated_impact=(
                    "Eliminates single-points-of-failure; enables vacation coverage "
                    "and smoother scaling."
                ),
                action_steps=[
                    "Identify all single-point-of-failure steps from the Role Assignments.",
                    "Pair each primary owner with a backup trainee.",
                    "Schedule shadowing sessions using the SOP as a guide.",
                    "Validate competency with observed task completion.",
                ],
                kpis=[
                    "Percentage of steps with trained backup",
                    "Cross-training completion rate",
                    "Business continuity coverage ratio",
                ],
            )
        )

        recommendations.append(
            Recommendation(
                title="Build Remaining SOPs in Priority Order",
                description=(
                    "Use the priority assessment to schedule SOP creation for all "
                    "remaining processes over the next quarter. Assign one SOP per "
                    "week to maintain momentum without overwhelming the team."
                ),
                rationale=(
                    "Complete SOP coverage enables consistent quality, easier scaling, "
                    "and faster onboarding across all business functions."
                ),
                priority=Priority.MEDIUM,
                effort=EffortLevel.MEDIUM_TERM,
                estimated_impact="Full process documentation within one quarter.",
                action_steps=[
                    "Create a SOP development calendar based on the priority ranking.",
                    "Assign a process owner and a documentation partner for each SOP.",
                    "Use the SOP template provided to maintain consistency.",
                    "Review and approve each SOP before publication.",
                    "Store all SOPs in a central, version-controlled repository.",
                ],
                kpis=[
                    "Number of SOPs completed vs. planned",
                    "SOP coverage percentage",
                    "Average time to create one SOP",
                ],
            )
        )

        recommendations.append(
            Recommendation(
                title="Launch SOP-Based Onboarding Program",
                description=(
                    "Convert the training integration plans from this report into a "
                    "formal onboarding program. New hires should work through SOP-based "
                    "checklists during their first 30 days."
                ),
                rationale=(
                    "Structured onboarding reduces time-to-productivity and ensures "
                    "consistent quality from day one."
                ),
                priority=Priority.MEDIUM,
                effort=EffortLevel.MEDIUM_TERM,
                estimated_impact=(
                    "Reduced onboarding time by 30-50%; new hires productive sooner."
                ),
                action_steps=[
                    "Compile onboarding checklists from the Training Integration section.",
                    "Create a 30-day onboarding schedule mapped to SOP training.",
                    "Assign a mentor/buddy for each new hire.",
                    "Build simple assessments to verify competency at each milestone.",
                    "Collect feedback from new hires to iterate on the program.",
                ],
                kpis=[
                    "Time to full productivity for new hires",
                    "Onboarding satisfaction score",
                    "First-90-day error rate for new hires",
                ],
            )
        )

        return recommendations

    def _build_kpis(self) -> list[KPI]:
        """Define KPIs the business should track for SOP effectiveness."""
        return [
            KPI(
                name="SOP Coverage Rate",
                current_value="To be assessed",
                target_value="100% of core processes documented",
                measurement_method="Count of documented SOPs / total identified processes",
                frequency="monthly",
            ),
            KPI(
                name="Process Error Rate",
                current_value="To be baselined",
                target_value="< 2% per process",
                measurement_method="Errors or rework incidents per process execution",
                frequency="weekly",
            ),
            KPI(
                name="Quality Checkpoint Pass Rate",
                current_value="Not yet tracked",
                target_value="> 95%",
                measurement_method="Checkpoints passed on first attempt / total checkpoints",
                frequency="weekly",
            ),
            KPI(
                name="Cross-Training Coverage",
                current_value="To be assessed",
                target_value="Every critical step has at least one backup",
                measurement_method="Steps with trained backup / total critical steps",
                frequency="monthly",
            ),
            KPI(
                name="New Hire Time-to-Competency",
                current_value="To be baselined",
                target_value="30% reduction from current baseline",
                measurement_method="Days from start date to independent task completion",
                frequency="quarterly",
            ),
            KPI(
                name="SOP Revision Frequency",
                current_value="Not yet tracked",
                target_value="Reviewed quarterly; updated as needed",
                measurement_method="Date of last review per SOP",
                frequency="quarterly",
            ),
        ]

    def _build_action_items(self, sections: dict[str, str]) -> list[ActionItem]:
        """Generate prioritized action items from the analysis."""
        return [
            ActionItem(
                action="Review and finalize the top 3 SOP drafts with process owners",
                owner="Operations Lead",
                deadline="Within 1 week",
                priority=Priority.HIGH,
            ),
            ActionItem(
                action="Distribute finalized SOPs and conduct team walkthroughs",
                owner="Operations Lead",
                deadline="Within 2 weeks",
                priority=Priority.HIGH,
                dependencies=["Review and finalize the top 3 SOP drafts"],
            ),
            ActionItem(
                action="Implement quality checkpoints for top 3 processes",
                owner="Quality / Operations Lead",
                deadline="Within 2 weeks",
                priority=Priority.HIGH,
                dependencies=["Distribute finalized SOPs"],
            ),
            ActionItem(
                action="Identify and begin cross-training for single-points-of-failure",
                owner="Department Managers",
                deadline="Within 4 weeks",
                priority=Priority.MEDIUM,
            ),
            ActionItem(
                action="Schedule remaining SOP development on a weekly cadence",
                owner="Operations Lead",
                deadline="Within 2 weeks",
                priority=Priority.MEDIUM,
            ),
            ActionItem(
                action="Set up central SOP repository with version control",
                owner="Operations Lead / IT",
                deadline="Within 1 week",
                priority=Priority.MEDIUM,
            ),
            ActionItem(
                action="Build onboarding checklists from training integration plans",
                owner="HR / Operations Lead",
                deadline="Within 4 weeks",
                priority=Priority.MEDIUM,
                dependencies=["Finalize top 3 SOPs"],
            ),
            ActionItem(
                action="Baseline current error rates and time-to-competency metrics",
                owner="Operations Lead",
                deadline="Within 2 weeks",
                priority=Priority.MEDIUM,
            ),
        ]

    def _build_executive_summary(self, sections: dict[str, str]) -> str:
        """Compose a concise executive summary from the parsed sections."""
        inventory_text = sections.get("PROCESS_INVENTORY", "")
        priority_text = sections.get("PRIORITY_ASSESSMENT", "")

        # Count processes mentioned (rough heuristic: count list items)
        process_count = len(re.findall(r"(?m)^[-*\d]+[\.\)]\s", inventory_text))
        if process_count == 0:
            process_count = len(re.findall(r"\*\*.*?\*\*", inventory_text))

        count_str = f"{process_count} core processes" if process_count > 3 else "multiple core processes"

        return (
            f"This report identifies {count_str} across service delivery, sales, "
            f"administration, and support functions. Each process has been assessed "
            f"for documentation priority based on financial impact of failure, "
            f"execution frequency, complexity, customer exposure, and key-person "
            f"dependency. Full SOP drafts have been produced for the three "
            f"highest-priority processes, with outlines provided for the remainder. "
            f"A quality checkpoint framework, RACI-based role assignments, and "
            f"training integration plans are included to ensure the SOPs translate "
            f"into consistent daily execution and faster onboarding."
        )
