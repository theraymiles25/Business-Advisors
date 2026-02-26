from __future__ import annotations
import json
import time
from pathlib import Path
from typing import Optional

from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn, TimeElapsedColumn
from rich.table import Table

from config.settings import TIER_1, TIER_2, TIER_3, TIER_4, OUTPUT_DIR
from models.business_profile import BusinessProfile
from models.financial_profile import FinancialProfile
from models.agent_report import AgentReport

from agents.business_overview.agent import BusinessOverviewAgent
from agents.financial_health.agent import FinancialHealthAgent
from agents.customer_intelligence.agent import CustomerIntelligenceAgent
from agents.competitive_analysis.agent import CompetitiveAnalysisAgent
from agents.talent_team.agent import TalentTeamAgent
from agents.sop.agent import SOPAgent
from agents.operations_efficiency.agent import OperationsEfficiencyAgent
from agents.product_service_development.agent import ProductServiceDevelopmentAgent
from agents.revenue_model.agent import RevenueModelAgent
from agents.sales_marketing.agent import SalesMarketingAgent
from agents.scaling.agent import ScalingAgent
from agents.risk_compliance.agent import RiskComplianceAgent
from agents.strategic_synthesis.agent import StrategicSynthesisAgent

console = Console()

AGENT_REGISTRY = {
    "business_overview": BusinessOverviewAgent,
    "financial_health": FinancialHealthAgent,
    "customer_intelligence": CustomerIntelligenceAgent,
    "competitive_analysis": CompetitiveAnalysisAgent,
    "talent_team": TalentTeamAgent,
    "sop": SOPAgent,
    "operations_efficiency": OperationsEfficiencyAgent,
    "product_service_development": ProductServiceDevelopmentAgent,
    "revenue_model": RevenueModelAgent,
    "sales_marketing": SalesMarketingAgent,
    "scaling": ScalingAgent,
    "risk_compliance": RiskComplianceAgent,
    "strategic_synthesis": StrategicSynthesisAgent,
}


class Pipeline:
    """Orchestrates the execution of all Business Advisor agents in the correct order."""

    def __init__(
        self,
        business_profile: BusinessProfile,
        financial_profile: Optional[FinancialProfile] = None,
        client_name: Optional[str] = None,
        agents_to_run: Optional[list[str]] = None,
        model: Optional[str] = None,
    ):
        self.business_profile = business_profile
        self.financial_profile = financial_profile
        self.client_name = client_name or business_profile.business_name.lower().replace(" ", "_")
        self.agents_to_run = agents_to_run
        self.model = model
        self.reports: dict[str, AgentReport] = {}
        self.execution_log: list[dict] = []

    def run(self) -> dict[str, AgentReport]:
        """Run all agents in tiered order and return all reports."""
        console.print(
            Panel(
                f"[bold]Business Advisors Suite[/bold]\n"
                f"Client: {self.business_profile.business_name}\n"
                f"Agents: {len(self._get_agents_to_run())}",
                title="Starting Analysis",
                border_style="blue",
            )
        )

        tiers = [
            ("Tier 1: Foundation", TIER_1),
            ("Tier 2: Financial Context", TIER_2),
            ("Tier 3: Domain Analysis", TIER_3),
            ("Tier 4: Strategic Synthesis", TIER_4),
        ]

        for tier_name, tier_agents in tiers:
            agents_in_tier = [a for a in tier_agents if a in self._get_agents_to_run()]
            if not agents_in_tier:
                continue

            console.print(f"\n[bold cyan]{'=' * 60}[/bold cyan]")
            console.print(f"[bold cyan]{tier_name}[/bold cyan]")
            console.print(f"[bold cyan]{'=' * 60}[/bold cyan]")

            for agent_name in agents_in_tier:
                self._run_agent(agent_name)

        self._save_all_reports()
        self._print_summary()

        return self.reports

    def run_single(self, agent_name: str) -> AgentReport:
        """Run a single agent with its dependencies."""
        agent_cls = AGENT_REGISTRY.get(agent_name)
        if not agent_cls:
            raise ValueError(f"Unknown agent: {agent_name}. Available: {list(AGENT_REGISTRY.keys())}")

        agent = agent_cls() if not self.model else agent_cls(model=self.model)

        # Run dependencies first
        for dep in agent.depends_on:
            if dep not in self.reports:
                console.print(f"[yellow]Running dependency: {dep}[/yellow]")
                self._run_agent(dep)

        self._run_agent(agent_name)
        self._save_all_reports()

        return self.reports[agent_name]

    def _get_agents_to_run(self) -> list[str]:
        """Get the list of agents to run, respecting user selection."""
        if self.agents_to_run:
            return self.agents_to_run
        return list(AGENT_REGISTRY.keys())

    def _run_agent(self, agent_name: str):
        """Run a single agent and store its report."""
        if agent_name in self.reports:
            return  # Already ran

        agent_cls = AGENT_REGISTRY.get(agent_name)
        if not agent_cls:
            console.print(f"[red]Unknown agent: {agent_name}[/red]")
            return

        agent = agent_cls() if not self.model else agent_cls(model=self.model)

        # Check dependencies
        for dep in agent.depends_on:
            if dep not in self.reports and dep in self._get_agents_to_run():
                console.print(f"[yellow]  Dependency {dep} not yet run, running now...[/yellow]")
                self._run_agent(dep)

        console.print(f"\n[bold green]Running: {agent.display_name}[/bold green]")

        start_time = time.time()

        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            TimeElapsedColumn(),
            console=console,
        ) as progress:
            task = progress.add_task(f"Analyzing...", total=None)

            try:
                report = agent.run(
                    business_profile=self.business_profile,
                    financial_profile=self.financial_profile if agent.requires_financial_profile else None,
                    prior_reports=self.reports if agent.depends_on else None,
                )

                elapsed = time.time() - start_time
                self.reports[agent_name] = report

                self.execution_log.append({
                    "agent": agent_name,
                    "display_name": agent.display_name,
                    "status": "success",
                    "elapsed_seconds": round(elapsed, 1),
                    "findings_count": len(report.findings),
                    "recommendations_count": len(report.recommendations),
                })

                progress.update(task, completed=True)
                console.print(
                    f"  [green]Completed in {elapsed:.1f}s — "
                    f"{len(report.findings)} findings, "
                    f"{len(report.recommendations)} recommendations[/green]"
                )

            except Exception as e:
                elapsed = time.time() - start_time
                self.execution_log.append({
                    "agent": agent_name,
                    "display_name": agent.display_name,
                    "status": "error",
                    "elapsed_seconds": round(elapsed, 1),
                    "error": str(e),
                })
                console.print(f"  [red]Error: {e}[/red]")

    def _save_all_reports(self):
        """Save all reports to the client output directory."""
        client_dir = OUTPUT_DIR / self.client_name / "reports"
        client_dir.mkdir(parents=True, exist_ok=True)

        for agent_name, report in self.reports.items():
            agent_cls = AGENT_REGISTRY[agent_name]
            agent = agent_cls() if not self.model else agent_cls(model=self.model)
            agent.report = report
            md_path, json_path = agent.save_report(self.client_name)
            console.print(f"  [dim]Saved: {md_path.name}[/dim]")

        # Save business profile
        profile_path = OUTPUT_DIR / self.client_name / "business_profile.json"
        profile_path.write_text(self.business_profile.model_dump_json(indent=2))

        # Save financial profile if present
        if self.financial_profile:
            fin_path = OUTPUT_DIR / self.client_name / "financial_profile.json"
            fin_path.write_text(self.financial_profile.model_dump_json(indent=2))

        # Save execution log
        log_path = OUTPUT_DIR / self.client_name / "execution_log.json"
        log_path.write_text(json.dumps(self.execution_log, indent=2))

        console.print(f"\n[bold]All reports saved to: {client_dir}[/bold]")

    def _print_summary(self):
        """Print a summary table of all agent results."""
        table = Table(title="Execution Summary", border_style="blue")
        table.add_column("Agent", style="bold")
        table.add_column("Status", justify="center")
        table.add_column("Time", justify="right")
        table.add_column("Findings", justify="right")
        table.add_column("Recommendations", justify="right")

        for entry in self.execution_log:
            status = "[green]OK[/green]" if entry["status"] == "success" else "[red]FAIL[/red]"
            table.add_row(
                entry["display_name"],
                status,
                f"{entry['elapsed_seconds']}s",
                str(entry.get("findings_count", "-")),
                str(entry.get("recommendations_count", "-")),
            )

        console.print()
        console.print(table)

        # Total stats
        total_findings = sum(e.get("findings_count", 0) for e in self.execution_log)
        total_recs = sum(e.get("recommendations_count", 0) for e in self.execution_log)
        total_time = sum(e.get("elapsed_seconds", 0) for e in self.execution_log)

        console.print(
            Panel(
                f"Total Findings: {total_findings}\n"
                f"Total Recommendations: {total_recs}\n"
                f"Total Time: {total_time:.1f}s",
                title="Totals",
                border_style="green",
            )
        )
