"""Action Plan Builder Skill - Converts recommendations into concrete action items.

Transforms prioritized recommendations into detailed action plans with
timelines, ownership assignments, dependencies, milestones, and
success criteria.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, timedelta
from typing import Optional

from models.agent_report import (
    AgentReport,
    ActionItem,
    Recommendation,
    Priority,
    EffortLevel,
)


@dataclass
class Milestone:
    """A checkpoint within an action plan."""

    title: str
    description: str = ""
    due_date: str = ""
    deliverables: list[str] = field(default_factory=list)
    status: str = "pending"


@dataclass
class DetailedActionItem:
    """An action item with full planning detail."""

    action: str
    description: str = ""
    owner: str = ""
    priority: Priority = Priority.MEDIUM
    start_date: str = ""
    due_date: str = ""
    estimated_hours: Optional[float] = None
    dependencies: list[str] = field(default_factory=list)
    milestones: list[Milestone] = field(default_factory=list)
    success_criteria: list[str] = field(default_factory=list)
    resources_needed: list[str] = field(default_factory=list)
    risks: list[str] = field(default_factory=list)
    status: str = "pending"
    notes: str = ""

    def to_action_item(self) -> ActionItem:
        """Convert to a standard ActionItem model object."""
        return ActionItem(
            action=self.action,
            owner=self.owner,
            deadline=self.due_date,
            priority=self.priority,
            status=self.status,
            dependencies=self.dependencies,
        )


@dataclass
class ActionPlan:
    """A complete action plan with phases and items."""

    title: str
    business_name: str
    created_date: str = ""
    phases: list[ActionPhase] = field(default_factory=list)
    notes: str = ""

    def get_all_items(self) -> list[DetailedActionItem]:
        """Return all action items across all phases."""
        items = []
        for phase in self.phases:
            items.extend(phase.items)
        return items

    def get_critical_path(self) -> list[DetailedActionItem]:
        """Return items on the critical path (no slack in dependencies)."""
        return [
            item for phase in self.phases
            for item in phase.items
            if item.priority in (Priority.CRITICAL, Priority.HIGH)
        ]


@dataclass
class ActionPhase:
    """A phase or stage in the action plan."""

    name: str
    description: str = ""
    start_date: str = ""
    end_date: str = ""
    items: list[DetailedActionItem] = field(default_factory=list)


class ActionPlanBuilderSkill:
    """Converts recommendations into detailed, actionable implementation plans.

    Creates structured action plans with phases, milestones, ownership,
    dependencies, and timelines. Plans can be generated from individual
    recommendations or from full agent reports.
    """

    # Timeline defaults for different effort levels
    EFFORT_TIMELINES = {
        EffortLevel.QUICK_WIN: {"days": 7, "phase": "Immediate"},
        EffortLevel.SHORT_TERM: {"days": 30, "phase": "Short-Term"},
        EffortLevel.MEDIUM_TERM: {"days": 90, "phase": "Medium-Term"},
        EffortLevel.LONG_TERM: {"days": 180, "phase": "Long-Term"},
    }

    # ------------------------------------------------------------------
    # Prompt generation
    # ------------------------------------------------------------------

    def get_prompt(self, recommendations: list[Recommendation]) -> str:
        """Return a prompt for the LLM to build detailed action plans.

        Args:
            recommendations: List of recommendations to convert.

        Returns:
            A structured action planning prompt.
        """
        rec_text = self._format_recommendations(recommendations)

        return (
            "You are a project management expert. Convert each recommendation "
            "into a detailed, actionable implementation plan.\n\n"
            "RECOMMENDATIONS:\n\n"
            f"{rec_text}\n\n"
            "For each recommendation, create an action plan with:\n\n"
            "1. ACTION ITEMS (break into 3-7 specific, measurable steps)\n"
            "   For each action item:\n"
            "   - Specific task description\n"
            "   - Suggested owner/role responsible\n"
            "   - Estimated time to complete\n"
            "   - Dependencies (what must be done first)\n"
            "   - Resources needed (people, tools, budget)\n"
            "   - Success criteria (how you know it's done)\n\n"
            "2. MILESTONES (2-4 checkpoints)\n"
            "   - Title and description\n"
            "   - Target date (relative, e.g., 'Week 2')\n"
            "   - Deliverables at this checkpoint\n\n"
            "3. RISKS & MITIGATION\n"
            "   - What could go wrong\n"
            "   - How to prevent or respond\n\n"
            "4. TIMELINE\n"
            "   - Start date (relative)\n"
            "   - Key dates\n"
            "   - Completion date\n\n"
            "Group the recommendations into implementation phases:\n"
            "- Phase 1: Immediate (Week 1-2) - Quick wins\n"
            "- Phase 2: Short-Term (Month 1-3)\n"
            "- Phase 3: Medium-Term (Month 3-6)\n"
            "- Phase 4: Long-Term (Month 6+)\n"
        )

    def format_context(self, plan: ActionPlan) -> str:
        """Format an action plan as a context block.

        Args:
            plan: The action plan to format.

        Returns:
            A formatted context string.
        """
        lines = [
            f"ACTION PLAN: {plan.title}",
            f"Business: {plan.business_name}",
            f"Phases: {len(plan.phases)}",
            f"Total Actions: {len(plan.get_all_items())}",
        ]
        for phase in plan.phases:
            lines.append(f"\n  {phase.name} ({len(phase.items)} items):")
            for item in phase.items:
                status = item.status.upper()
                lines.append(
                    f"    [{status}] {item.action} - {item.owner or 'Unassigned'} "
                    f"(due: {item.due_date or 'TBD'})"
                )
        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Action plan generation
    # ------------------------------------------------------------------

    def build_from_recommendation(
        self,
        recommendation: Recommendation,
        start_date: Optional[date] = None,
    ) -> list[DetailedActionItem]:
        """Convert a single recommendation into detailed action items.

        Uses the recommendation's action_steps if available, otherwise
        creates a single top-level action item.

        Args:
            recommendation: The recommendation to convert.
            start_date: Start date for timeline calculations. Defaults to today.

        Returns:
            List of DetailedActionItem objects.
        """
        start = start_date or date.today()
        timeline = self.EFFORT_TIMELINES.get(
            recommendation.effort,
            {"days": 90, "phase": "Medium-Term"},
        )
        total_days = timeline["days"]

        items: list[DetailedActionItem] = []

        if recommendation.action_steps:
            step_count = len(recommendation.action_steps)
            days_per_step = max(1, total_days // step_count)

            for i, step in enumerate(recommendation.action_steps):
                step_start = start + timedelta(days=i * days_per_step)
                step_due = step_start + timedelta(days=days_per_step)

                # First step depends on nothing; subsequent steps depend on previous
                deps = (
                    [recommendation.action_steps[i - 1][:50]] if i > 0 else []
                )
                deps.extend(recommendation.dependencies)

                items.append(
                    DetailedActionItem(
                        action=step,
                        description=f"Part of: {recommendation.title}",
                        owner=recommendation.owner,
                        priority=recommendation.priority,
                        start_date=step_start.isoformat(),
                        due_date=step_due.isoformat(),
                        dependencies=deps,
                        success_criteria=(
                            recommendation.kpis[:2] if i == step_count - 1 else []
                        ),
                    )
                )
        else:
            end = start + timedelta(days=total_days)
            items.append(
                DetailedActionItem(
                    action=recommendation.title,
                    description=recommendation.description,
                    owner=recommendation.owner,
                    priority=recommendation.priority,
                    start_date=start.isoformat(),
                    due_date=end.isoformat(),
                    dependencies=recommendation.dependencies,
                    success_criteria=recommendation.kpis,
                )
            )

        return items

    def build_action_plan(
        self,
        recommendations: list[Recommendation],
        business_name: str,
        start_date: Optional[date] = None,
    ) -> ActionPlan:
        """Build a complete phased action plan from multiple recommendations.

        Groups recommendations into phases based on their effort level
        and generates detailed action items with timelines.

        Args:
            recommendations: List of recommendations to plan.
            business_name: Name of the business.
            start_date: Plan start date. Defaults to today.

        Returns:
            A complete ActionPlan with phases and items.
        """
        start = start_date or date.today()
        plan = ActionPlan(
            title=f"Implementation Plan - {business_name}",
            business_name=business_name,
            created_date=start.isoformat(),
        )

        # Group by effort level
        groups: dict[str, list[Recommendation]] = {
            "Immediate": [],
            "Short-Term": [],
            "Medium-Term": [],
            "Long-Term": [],
        }

        for rec in recommendations:
            timeline = self.EFFORT_TIMELINES.get(
                rec.effort, {"days": 90, "phase": "Medium-Term"}
            )
            groups[timeline["phase"]].append(rec)

        # Build phases
        phase_offsets = {
            "Immediate": 0,
            "Short-Term": 14,
            "Medium-Term": 90,
            "Long-Term": 180,
        }
        phase_descriptions = {
            "Immediate": "Quick wins and critical fixes (Weeks 1-2)",
            "Short-Term": "High-impact initiatives (Months 1-3)",
            "Medium-Term": "Strategic improvements (Months 3-6)",
            "Long-Term": "Transformational initiatives (6+ months)",
        }

        for phase_name in ["Immediate", "Short-Term", "Medium-Term", "Long-Term"]:
            recs = groups[phase_name]
            if not recs:
                continue

            offset = phase_offsets[phase_name]
            phase_start = start + timedelta(days=offset)

            phase_items: list[DetailedActionItem] = []
            for rec in recs:
                items = self.build_from_recommendation(rec, start_date=phase_start)
                phase_items.extend(items)

            phase_end = max(
                (
                    date.fromisoformat(item.due_date)
                    for item in phase_items
                    if item.due_date
                ),
                default=phase_start,
            )

            phase = ActionPhase(
                name=f"Phase: {phase_name}",
                description=phase_descriptions[phase_name],
                start_date=phase_start.isoformat(),
                end_date=phase_end.isoformat(),
                items=phase_items,
            )
            plan.phases.append(phase)

        return plan

    def build_from_reports(
        self,
        reports: list[AgentReport],
        business_name: str,
        start_date: Optional[date] = None,
    ) -> ActionPlan:
        """Build an action plan from all recommendations across multiple reports.

        Args:
            reports: List of agent reports.
            business_name: Name of the business.
            start_date: Plan start date.

        Returns:
            A consolidated ActionPlan.
        """
        all_recs: list[Recommendation] = []
        for report in reports:
            all_recs.extend(report.recommendations)

        # Sort by priority (critical first) then by effort (quick wins first)
        priority_order = {
            Priority.CRITICAL: 0,
            Priority.HIGH: 1,
            Priority.MEDIUM: 2,
            Priority.LOW: 3,
        }
        effort_order = {
            EffortLevel.QUICK_WIN: 0,
            EffortLevel.SHORT_TERM: 1,
            EffortLevel.MEDIUM_TERM: 2,
            EffortLevel.LONG_TERM: 3,
        }
        all_recs.sort(
            key=lambda r: (priority_order.get(r.priority, 2), effort_order.get(r.effort, 2))
        )

        return self.build_action_plan(all_recs, business_name, start_date)

    # ------------------------------------------------------------------
    # Export to standard ActionItem models
    # ------------------------------------------------------------------

    def to_action_items(self, plan: ActionPlan) -> list[ActionItem]:
        """Convert a full ActionPlan to a list of standard ActionItem models.

        Args:
            plan: The action plan.

        Returns:
            List of ActionItem model objects.
        """
        return [item.to_action_item() for item in plan.get_all_items()]

    # ------------------------------------------------------------------
    # Markdown output
    # ------------------------------------------------------------------

    def format_plan_markdown(self, plan: ActionPlan) -> str:
        """Render an action plan as a Markdown document.

        Args:
            plan: The action plan.

        Returns:
            Markdown-formatted string.
        """
        lines = [
            f"# {plan.title}",
            f"**Created:** {plan.created_date}",
            "",
        ]

        for phase in plan.phases:
            lines.append(f"## {phase.name}")
            lines.append(f"*{phase.description}*")
            if phase.start_date and phase.end_date:
                lines.append(f"**Timeline:** {phase.start_date} to {phase.end_date}")
            lines.append("")

            for i, item in enumerate(phase.items, 1):
                status_icon = {"pending": "[ ]", "in_progress": "[~]", "completed": "[x]"}.get(
                    item.status, "[ ]"
                )
                lines.append(
                    f"{i}. {status_icon} **{item.action}** "
                    f"[{item.priority.value.upper()}]"
                )
                if item.owner:
                    lines.append(f"   - **Owner:** {item.owner}")
                if item.due_date:
                    lines.append(f"   - **Due:** {item.due_date}")
                if item.estimated_hours:
                    lines.append(f"   - **Estimated Hours:** {item.estimated_hours}")
                if item.dependencies:
                    lines.append(
                        f"   - **Dependencies:** {', '.join(item.dependencies)}"
                    )
                if item.success_criteria:
                    lines.append("   - **Success Criteria:**")
                    for sc in item.success_criteria:
                        lines.append(f"     - {sc}")
                if item.resources_needed:
                    lines.append(
                        f"   - **Resources:** {', '.join(item.resources_needed)}"
                    )
                lines.append("")

        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _format_recommendations(self, recommendations: list[Recommendation]) -> str:
        """Format recommendations for inclusion in a prompt."""
        lines: list[str] = []
        for i, rec in enumerate(recommendations, 1):
            lines.append(f"{i}. {rec.title} [{rec.priority.value.upper()}]")
            lines.append(f"   {rec.description}")
            lines.append(f"   Effort: {rec.effort.value}")
            if rec.action_steps:
                lines.append("   Existing steps:")
                for step in rec.action_steps:
                    lines.append(f"     - {step}")
            if rec.dependencies:
                lines.append(f"   Dependencies: {', '.join(rec.dependencies)}")
            if rec.owner:
                lines.append(f"   Owner: {rec.owner}")
            lines.append("")
        return "\n".join(lines)
