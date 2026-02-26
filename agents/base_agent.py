from __future__ import annotations
import json
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any, Optional

import anthropic

from config.settings import ANTHROPIC_API_KEY, DEFAULT_MODEL, MAX_TOKENS, OUTPUT_DIR
from models.business_profile import BusinessProfile
from models.financial_profile import FinancialProfile
from models.agent_report import AgentReport


class BaseAgent(ABC):
    """Base class for all Business Advisor agents."""

    name: str = ""
    display_name: str = ""
    description: str = ""
    requires_business_profile: bool = True
    requires_financial_profile: bool = False
    depends_on: list[str] = []

    def __init__(self, model: str = DEFAULT_MODEL):
        self.client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
        self.model = model
        self.report: Optional[AgentReport] = None

    @abstractmethod
    def get_system_prompt(self) -> str:
        """Return the system prompt that defines this agent's role and expertise."""
        ...

    @abstractmethod
    def get_analysis_prompt(
        self,
        business_profile: BusinessProfile,
        financial_profile: Optional[FinancialProfile] = None,
        prior_reports: Optional[dict[str, AgentReport]] = None,
    ) -> str:
        """Build the analysis prompt with all context this agent needs."""
        ...

    @abstractmethod
    def parse_response(self, response_text: str, business_name: str) -> AgentReport:
        """Parse the LLM response into a structured AgentReport."""
        ...

    def run(
        self,
        business_profile: BusinessProfile,
        financial_profile: Optional[FinancialProfile] = None,
        prior_reports: Optional[dict[str, AgentReport]] = None,
    ) -> AgentReport:
        """Execute the agent's analysis and return a structured report."""
        system_prompt = self.get_system_prompt()
        analysis_prompt = self.get_analysis_prompt(
            business_profile, financial_profile, prior_reports
        )

        response = self.client.messages.create(
            model=self.model,
            max_tokens=MAX_TOKENS,
            system=system_prompt,
            messages=[{"role": "user", "content": analysis_prompt}],
        )

        response_text = response.content[0].text
        self.report = self.parse_response(response_text, business_profile.business_name)
        return self.report

    def call_skill(
        self,
        skill_prompt: str,
        context: str,
        system_override: Optional[str] = None,
    ) -> str:
        """Call a skill by sending a focused prompt to the LLM."""
        system = system_override or self.get_system_prompt()
        response = self.client.messages.create(
            model=self.model,
            max_tokens=MAX_TOKENS,
            system=system,
            messages=[
                {"role": "user", "content": f"{skill_prompt}\n\nContext:\n{context}"}
            ],
        )
        return response.content[0].text

    def format_business_context(self, profile: BusinessProfile) -> str:
        """Format the business profile into a readable context block."""
        lines = [
            f"Business Name: {profile.business_name}",
            f"Industry: {profile.industry}",
        ]
        if profile.sub_industry:
            lines.append(f"Sub-Industry: {profile.sub_industry}")
        if profile.years_in_operation:
            lines.append(f"Years in Operation: {profile.years_in_operation}")
        if profile.team_size:
            lines.append(f"Team Size: {profile.team_size}")
        if profile.location:
            lines.append(f"Location: {profile.location}")
        if profile.value_proposition:
            lines.append(f"Value Proposition: {profile.value_proposition}")

        if profile.offerings:
            lines.append("\nOfferings:")
            for o in profile.offerings:
                lines.append(
                    f"  - {o.name} ({o.offering_type.value}): {o.description}"
                )
                if o.pricing:
                    lines.append(f"    Pricing: {o.pricing}")
                if o.target_customer:
                    lines.append(f"    Target Customer: {o.target_customer}")

        if profile.customer_segments:
            lines.append("\nCustomer Segments:")
            for seg in profile.customer_segments:
                lines.append(f"  - {seg.name}: {seg.description}")

        if profile.current_challenges:
            lines.append("\nCurrent Challenges:")
            for ch in profile.current_challenges:
                lines.append(f"  - {ch}")

        if profile.goals_short_term:
            lines.append("\nShort-Term Goals:")
            for g in profile.goals_short_term:
                lines.append(f"  - {g}")

        if profile.goals_long_term:
            lines.append("\nLong-Term Goals:")
            for g in profile.goals_long_term:
                lines.append(f"  - {g}")

        if profile.swot:
            lines.append("\nSWOT Analysis:")
            lines.append(f"  Strengths: {', '.join(profile.swot.strengths)}")
            lines.append(f"  Weaknesses: {', '.join(profile.swot.weaknesses)}")
            lines.append(f"  Opportunities: {', '.join(profile.swot.opportunities)}")
            lines.append(f"  Threats: {', '.join(profile.swot.threats)}")

        return "\n".join(lines)

    def format_financial_context(self, profile: FinancialProfile) -> str:
        """Format the financial profile into a readable context block."""
        lines = ["FINANCIAL CONTEXT:"]

        if profile.annual_revenue:
            lines.append(f"Annual Revenue: ${profile.annual_revenue:,.2f}")
        if profile.monthly_revenue:
            lines.append(f"Monthly Revenue: ${profile.monthly_revenue:,.2f}")
        if profile.annual_profit:
            lines.append(f"Annual Profit: ${profile.annual_profit:,.2f}")
        if profile.profit_margin_pct:
            lines.append(f"Profit Margin: {profile.profit_margin_pct:.1f}%")
        if profile.gross_margin_pct:
            lines.append(f"Gross Margin: {profile.gross_margin_pct:.1f}%")
        if profile.cash_reserves:
            lines.append(f"Cash Reserves: ${profile.cash_reserves:,.2f}")
        if profile.cash_runway_months:
            lines.append(f"Cash Runway: {profile.cash_runway_months:.1f} months")
        if profile.monthly_burn_rate:
            lines.append(f"Monthly Burn Rate: ${profile.monthly_burn_rate:,.2f}")

        if profile.revenue_streams:
            lines.append("\nRevenue Streams:")
            for rs in profile.revenue_streams:
                line = f"  - {rs.name}"
                if rs.annual_revenue:
                    line += f": ${rs.annual_revenue:,.2f}/yr"
                if rs.contribution_pct:
                    line += f" ({rs.contribution_pct:.1f}%)"
                if rs.margin_pct:
                    line += f" | Margin: {rs.margin_pct:.1f}%"
                lines.append(line)

        if profile.pct_revenue_from_top_client:
            lines.append(
                f"\nRevenue Concentration (Top Client): {profile.pct_revenue_from_top_client:.1f}%"
            )
        if profile.pct_revenue_from_top_5_clients:
            lines.append(
                f"Revenue Concentration (Top 5): {profile.pct_revenue_from_top_5_clients:.1f}%"
            )

        if profile.available_budget_for_growth:
            lines.append(
                f"\nAvailable Budget for Growth: ${profile.available_budget_for_growth:,.2f}"
            )
        if profile.available_budget_for_marketing:
            lines.append(
                f"Available Budget for Marketing: ${profile.available_budget_for_marketing:,.2f}"
            )
        if profile.available_budget_for_hiring:
            lines.append(
                f"Available Budget for Hiring: ${profile.available_budget_for_hiring:,.2f}"
            )

        if profile.ratios:
            r = profile.ratios
            lines.append("\nKey Ratios:")
            if r.cac:
                lines.append(f"  CAC: ${r.cac:,.2f}")
            if r.ltv:
                lines.append(f"  LTV: ${r.ltv:,.2f}")
            if r.ltv_to_cac_ratio:
                lines.append(f"  LTV:CAC: {r.ltv_to_cac_ratio:.1f}x")
            if r.revenue_per_employee:
                lines.append(
                    f"  Revenue per Employee: ${r.revenue_per_employee:,.2f}"
                )

        return "\n".join(lines)

    def format_prior_reports_context(
        self, prior_reports: dict[str, AgentReport]
    ) -> str:
        """Format prior agent reports into context for downstream agents."""
        lines = ["PRIOR AGENT FINDINGS:"]
        for agent_name, report in prior_reports.items():
            lines.append(f"\n--- {report.agent_display_name} ---")
            if report.executive_summary:
                lines.append(f"Summary: {report.executive_summary}")

            if report.get_high_priority_recommendations():
                lines.append("Key Recommendations:")
                for rec in report.get_high_priority_recommendations():
                    lines.append(
                        f"  - [{rec.priority.value.upper()}] {rec.title}: {rec.description}"
                    )

            if report.get_critical_findings():
                lines.append("Critical Findings:")
                for f in report.get_critical_findings():
                    lines.append(f"  - {f.title}: {f.description}")

        return "\n".join(lines)

    def save_report(self, client_name: str) -> tuple[Path, Path]:
        """Save the report as both MD and JSON to the client output folder."""
        if not self.report:
            raise ValueError("No report to save. Run the agent first.")

        client_dir = OUTPUT_DIR / client_name / "reports"
        client_dir.mkdir(parents=True, exist_ok=True)

        # Save JSON
        json_path = client_dir / f"{self.name}.json"
        json_path.write_text(self.report.model_dump_json(indent=2))

        # Save Markdown
        md_path = client_dir / f"{self.name}.md"
        md_path.write_text(self._render_markdown())

        return md_path, json_path

    def _render_markdown(self) -> str:
        """Render the report as a Markdown document."""
        r = self.report
        lines = [
            f"# {r.agent_display_name} Report",
            f"**Business:** {r.business_name}",
            f"**Generated:** {r.generated_at.strftime('%Y-%m-%d %H:%M')}",
            "",
            "---",
            "",
            "## Executive Summary",
            "",
            r.executive_summary,
            "",
        ]

        # Findings
        if r.findings:
            lines.append("## Key Findings")
            lines.append("")
            for f in r.findings:
                icon = {
                    "strength": "+",
                    "weakness": "-",
                    "opportunity": "*",
                    "threat": "!",
                    "observation": ">",
                    "gap": "?",
                    "risk": "!!",
                }.get(f.finding_type.value, "-")
                lines.append(f"### [{icon}] {f.title}")
                lines.append(f"{f.description}")
                if f.evidence:
                    lines.append(f"*Evidence: {f.evidence}*")
                if f.impact:
                    lines.append(f"*Impact: {f.impact}*")
                lines.append("")

        # Report sections
        for section_title, section_content in r.sections.items():
            lines.append(f"## {section_title}")
            lines.append("")
            lines.append(section_content)
            lines.append("")

        # Recommendations
        if r.recommendations:
            lines.append("## Recommendations")
            lines.append("")
            for i, rec in enumerate(r.recommendations, 1):
                lines.append(
                    f"### {i}. {rec.title} [{rec.priority.value.upper()}]"
                )
                lines.append(f"{rec.description}")
                if rec.rationale:
                    lines.append(f"**Rationale:** {rec.rationale}")
                lines.append(f"**Effort:** {rec.effort.value.replace('_', ' ').title()}")
                if rec.estimated_impact:
                    lines.append(f"**Expected Impact:** {rec.estimated_impact}")
                if rec.action_steps:
                    lines.append("**Action Steps:**")
                    for step in rec.action_steps:
                        lines.append(f"  1. {step}")
                if rec.kpis:
                    lines.append(f"**KPIs:** {', '.join(rec.kpis)}")
                lines.append("")

        # KPIs
        if r.kpis:
            lines.append("## KPIs to Track")
            lines.append("")
            lines.append("| KPI | Current | Target | Frequency |")
            lines.append("|-----|---------|--------|-----------|")
            for kpi in r.kpis:
                lines.append(
                    f"| {kpi.name} | {kpi.current_value} | {kpi.target_value} | {kpi.frequency} |"
                )
            lines.append("")

        # Action Items
        if r.action_items:
            lines.append("## Action Items")
            lines.append("")
            for item in r.action_items:
                lines.append(
                    f"- [ ] **{item.action}** [{item.priority.value}] — {item.deadline}"
                )
            lines.append("")

        # Follow-up Questions
        if r.follow_up_questions:
            lines.append("## Follow-Up Questions")
            lines.append("")
            for q in r.follow_up_questions:
                lines.append(f"- {q}")
            lines.append("")

        lines.append("---")
        lines.append(
            f"*Report generated by {r.agent_display_name} | Business Advisors Suite*"
        )

        return "\n".join(lines)
