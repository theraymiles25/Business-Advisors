#!/usr/bin/env python3
"""Business Advisors Suite — CLI Entry Point.

Run a comprehensive business analysis using AI-powered advisor agents.

Usage:
    python main.py analyze --client "Acme Corp" --intake
    python main.py analyze --client "Acme Corp" --profile business_profile.json
    python main.py analyze --client "Acme Corp" --profile business_profile.json --agents scaling,revenue_model
    python main.py list-agents
    python main.py run-agent scaling --client "Acme Corp" --profile business_profile.json
"""

import json
import sys
from pathlib import Path

import click
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from config.settings import AGENT_EXECUTION_ORDER, OUTPUT_DIR
from models.business_profile import BusinessProfile
from models.financial_profile import FinancialProfile
from orchestrator.pipeline import Pipeline, AGENT_REGISTRY

console = Console()


def load_profile(profile_path: str) -> BusinessProfile:
    """Load a business profile from a JSON file."""
    path = Path(profile_path)
    if not path.exists():
        console.print(f"[red]Profile not found: {profile_path}[/red]")
        sys.exit(1)
    data = json.loads(path.read_text())
    return BusinessProfile(**data)


def load_financial_profile(profile_path: str) -> FinancialProfile:
    """Load a financial profile from a JSON file."""
    path = Path(profile_path)
    if not path.exists():
        console.print(f"[red]Financial profile not found: {profile_path}[/red]")
        sys.exit(1)
    data = json.loads(path.read_text())
    return FinancialProfile(**data)


def run_intake() -> tuple[BusinessProfile, FinancialProfile]:
    """Run an interactive intake questionnaire to build profiles."""
    console.print(Panel("[bold]Business Intake Questionnaire[/bold]", border_style="blue"))

    # Basic info
    console.print("\n[bold cyan]Section 1: Basic Information[/bold cyan]")
    business_name = click.prompt("Business name")
    industry = click.prompt("Industry")
    sub_industry = click.prompt("Sub-industry (optional)", default="")
    business_type = click.prompt("Business type (LLC, Corp, Sole Prop, etc.)", default="")
    years = click.prompt("Years in operation", type=int, default=0)
    location = click.prompt("Location")
    website = click.prompt("Website (optional)", default="")
    team_size = click.prompt("Team size", type=int, default=1)

    # Mission and value
    console.print("\n[bold cyan]Section 2: Mission & Value[/bold cyan]")
    mission = click.prompt("Mission statement (optional)", default="")
    vision = click.prompt("Vision statement (optional)", default="")
    value_prop = click.prompt("What makes your business different from competitors?", default="")

    # Offerings
    console.print("\n[bold cyan]Section 3: Products & Services[/bold cyan]")
    offerings = []
    while True:
        add = click.confirm("Add a product or service?", default=bool(not offerings))
        if not add:
            break
        name = click.prompt("  Name")
        otype = click.prompt("  Type (service/product/hybrid)", default="service")
        desc = click.prompt("  Description")
        target = click.prompt("  Target customer", default="")
        pricing = click.prompt("  Pricing (e.g., $500/mo, $99/unit)", default="")
        offerings.append({
            "name": name,
            "offering_type": otype,
            "description": desc,
            "target_customer": target,
            "pricing": pricing,
        })

    # Customers
    console.print("\n[bold cyan]Section 4: Customers[/bold cyan]")
    total_customers = click.prompt("Total active customers (approx)", type=int, default=0)
    ideal_customer = click.prompt("Describe your ideal customer", default="")
    segments = []
    while click.confirm("Add a customer segment?", default=bool(not segments)):
        seg_name = click.prompt("  Segment name")
        seg_desc = click.prompt("  Description")
        segments.append({"name": seg_name, "description": seg_desc})

    # Challenges and goals
    console.print("\n[bold cyan]Section 5: Challenges & Goals[/bold cyan]")
    challenges = []
    while click.confirm("Add a current challenge?", default=bool(not challenges)):
        challenges.append(click.prompt("  Challenge"))

    goals_short = []
    while click.confirm("Add a short-term goal (next 12 months)?", default=bool(not goals_short)):
        goals_short.append(click.prompt("  Goal"))

    goals_long = []
    while click.confirm("Add a long-term goal (1-5 years)?", default=bool(not goals_long)):
        goals_long.append(click.prompt("  Goal"))

    # Tools
    console.print("\n[bold cyan]Section 6: Operations[/bold cyan]")
    tools_input = click.prompt("Tools/software used (comma-separated)", default="")
    tools = [t.strip() for t in tools_input.split(",") if t.strip()]

    # Financial info
    console.print("\n[bold cyan]Section 7: Financial Overview[/bold cyan]")
    annual_revenue = click.prompt("Annual revenue (approx)", type=float, default=0.0)
    monthly_expenses = click.prompt("Monthly expenses (approx)", type=float, default=0.0)
    profit_margin = click.prompt("Profit margin % (approx)", type=float, default=0.0)
    cash_reserves = click.prompt("Cash reserves (approx)", type=float, default=0.0)

    # Build profiles
    business_profile = BusinessProfile(
        business_name=business_name,
        industry=industry,
        sub_industry=sub_industry,
        business_type=business_type,
        years_in_operation=years if years > 0 else None,
        location=location,
        website=website,
        team_size=team_size if team_size > 0 else None,
        mission_statement=mission,
        vision_statement=vision,
        value_proposition=value_prop,
        offerings=offerings,
        customer_segments=segments,
        ideal_customer_profile=ideal_customer,
        total_active_customers=total_customers if total_customers > 0 else None,
        tools_and_software=tools,
        current_challenges=challenges,
        goals_short_term=goals_short,
        goals_long_term=goals_long,
    )

    financial_profile = FinancialProfile(
        annual_revenue=annual_revenue if annual_revenue > 0 else None,
        monthly_revenue=(annual_revenue / 12) if annual_revenue > 0 else None,
        monthly_expenses=monthly_expenses if monthly_expenses > 0 else None,
        annual_expenses=(monthly_expenses * 12) if monthly_expenses > 0 else None,
        profit_margin_pct=profit_margin if profit_margin > 0 else None,
        cash_reserves=cash_reserves if cash_reserves > 0 else None,
        monthly_burn_rate=monthly_expenses if monthly_expenses > 0 else None,
    )

    if annual_revenue > 0 and monthly_expenses > 0:
        monthly_rev = annual_revenue / 12
        monthly_profit = monthly_rev - monthly_expenses
        financial_profile.monthly_profit = monthly_profit
        financial_profile.annual_profit = monthly_profit * 12
        if cash_reserves > 0 and monthly_expenses > 0:
            financial_profile.cash_runway_months = cash_reserves / monthly_expenses

    return business_profile, financial_profile


@click.group()
def cli():
    """Business Advisors Suite — AI-powered business analysis."""
    pass


@cli.command()
def list_agents():
    """List all available advisor agents."""
    table = Table(title="Available Agents", border_style="blue")
    table.add_column("#", style="dim", justify="right")
    table.add_column("Agent ID", style="bold")
    table.add_column("Display Name")
    table.add_column("Depends On")

    for i, agent_name in enumerate(AGENT_EXECUTION_ORDER, 1):
        agent_cls = AGENT_REGISTRY[agent_name]
        agent = agent_cls()
        deps = ", ".join(agent.depends_on) if agent.depends_on else "None"
        table.add_row(str(i), agent_name, agent.display_name, deps)

    console.print(table)


@cli.command()
@click.option("--client", required=True, help="Client/business name for output folder")
@click.option("--profile", default=None, help="Path to business_profile.json")
@click.option("--financial", default=None, help="Path to financial_profile.json")
@click.option("--intake", is_flag=True, help="Run interactive intake questionnaire")
@click.option("--agents", default=None, help="Comma-separated list of agents to run (default: all)")
@click.option("--model", default=None, help="Override the default model")
def analyze(client, profile, financial, intake, agents, model):
    """Run a full business analysis."""
    if intake:
        business_profile, financial_profile = run_intake()
    elif profile:
        business_profile = load_profile(profile)
        financial_profile = load_financial_profile(financial) if financial else FinancialProfile()
    else:
        console.print("[red]Provide either --intake or --profile[/red]")
        sys.exit(1)

    agents_list = [a.strip() for a in agents.split(",")] if agents else None

    pipeline = Pipeline(
        business_profile=business_profile,
        financial_profile=financial_profile,
        client_name=client.lower().replace(" ", "_"),
        agents_to_run=agents_list,
        model=model,
    )

    reports = pipeline.run()
    console.print(f"\n[bold green]Analysis complete! {len(reports)} reports generated.[/bold green]")


@cli.command()
@click.argument("agent_name")
@click.option("--client", required=True, help="Client/business name")
@click.option("--profile", required=True, help="Path to business_profile.json")
@click.option("--financial", default=None, help="Path to financial_profile.json")
@click.option("--model", default=None, help="Override the default model")
def run_agent(agent_name, client, profile, financial, model):
    """Run a single agent (with its dependencies)."""
    if agent_name not in AGENT_REGISTRY:
        console.print(f"[red]Unknown agent: {agent_name}[/red]")
        console.print(f"Available: {', '.join(AGENT_REGISTRY.keys())}")
        sys.exit(1)

    business_profile = load_profile(profile)
    financial_profile = load_financial_profile(financial) if financial else FinancialProfile()

    pipeline = Pipeline(
        business_profile=business_profile,
        financial_profile=financial_profile,
        client_name=client.lower().replace(" ", "_"),
        model=model,
    )

    report = pipeline.run_single(agent_name)
    console.print(f"\n[bold green]{agent_name} complete![/bold green]")


@cli.command()
@click.option("--output", default="sample_profile.json", help="Output filename")
def generate_sample(output):
    """Generate a sample business profile JSON for reference."""
    sample = BusinessProfile(
        business_name="Acme Digital Agency",
        industry="Digital Marketing",
        sub_industry="Full-Service Agency",
        business_type="LLC",
        years_in_operation=5,
        location="Austin, TX",
        website="https://acmedigital.example.com",
        team_size=12,
        mission_statement="Help small businesses grow through digital marketing.",
        value_proposition="Data-driven marketing with transparent reporting and no long-term contracts.",
        offerings=[
            {
                "name": "SEO Services",
                "offering_type": "service",
                "description": "Search engine optimization including technical SEO, content strategy, and link building",
                "target_customer": "Small businesses with 10-100 employees",
                "pricing": "$2,000-5,000/mo retainer",
            },
            {
                "name": "PPC Management",
                "offering_type": "service",
                "description": "Google Ads and Meta Ads campaign management",
                "target_customer": "E-commerce businesses",
                "pricing": "$1,500/mo + 10% of ad spend",
            },
            {
                "name": "Website Design",
                "offering_type": "service",
                "description": "Custom website design and development",
                "target_customer": "New businesses needing online presence",
                "pricing": "$5,000-15,000 project",
            },
        ],
        customer_segments=[
            {"name": "Local SMBs", "description": "Small businesses in Austin metro area", "estimated_pct_of_revenue": 40},
            {"name": "E-commerce", "description": "Online retailers nationwide", "estimated_pct_of_revenue": 35},
            {"name": "SaaS Startups", "description": "Early-stage tech companies", "estimated_pct_of_revenue": 25},
        ],
        current_challenges=[
            "High client churn after 6 months",
            "Difficulty hiring experienced SEO specialists",
            "Over-reliance on founder for sales",
        ],
        goals_short_term=[
            "Reduce churn rate from 15% to 8%",
            "Hire 2 senior SEO specialists",
            "Launch productized service offering",
        ],
        goals_long_term=[
            "Reach $3M annual revenue",
            "Expand to 3 additional markets",
            "Build proprietary analytics platform",
        ],
        tools_and_software=["HubSpot", "SEMrush", "Google Analytics", "Slack", "Asana", "QuickBooks"],
    )

    path = Path(output)
    path.write_text(sample.model_dump_json(indent=2))
    console.print(f"[green]Sample profile saved to: {path}[/green]")

    # Also generate sample financial profile
    fin_sample = FinancialProfile(
        annual_revenue=1200000,
        monthly_revenue=100000,
        annual_expenses=960000,
        monthly_expenses=80000,
        annual_profit=240000,
        monthly_profit=20000,
        profit_margin_pct=20.0,
        gross_margin_pct=65.0,
        cash_reserves=150000,
        cash_runway_months=1.875,
        monthly_burn_rate=80000,
        revenue_streams=[
            {
                "name": "SEO Retainers",
                "annual_revenue": 480000,
                "contribution_pct": 40,
                "margin_pct": 70,
                "growth_trend": "growing",
            },
            {
                "name": "PPC Management",
                "annual_revenue": 360000,
                "contribution_pct": 30,
                "margin_pct": 55,
                "growth_trend": "stable",
            },
            {
                "name": "Website Projects",
                "annual_revenue": 360000,
                "contribution_pct": 30,
                "margin_pct": 60,
                "growth_trend": "declining",
            },
        ],
        pct_revenue_from_top_client=18.0,
        pct_revenue_from_top_5_clients=52.0,
        average_deal_size=3500,
        available_budget_for_growth=50000,
        available_budget_for_marketing=15000,
        available_budget_for_hiring=80000,
    )

    fin_path = Path(output.replace(".json", "_financial.json"))
    fin_path.write_text(fin_sample.model_dump_json(indent=2))
    console.print(f"[green]Sample financial profile saved to: {fin_path}[/green]")


if __name__ == "__main__":
    cli()
