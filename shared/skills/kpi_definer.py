"""KPI Definer Skill - Defines measurable KPIs for business recommendations.

Generates KPI definitions with targets, measurement methods, data sources,
and tracking frequencies. Maps recommendations to appropriate KPIs and
provides industry-standard KPI templates by business domain.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

from models.agent_report import AgentReport, KPI, Recommendation


# ---------------------------------------------------------------------------
# Domain-specific KPI templates
# ---------------------------------------------------------------------------

KPI_TEMPLATES = {
    "financial": {
        "label": "Financial KPIs",
        "kpis": [
            {
                "name": "Monthly Recurring Revenue (MRR)",
                "measurement_method": "Sum of all recurring revenue contracts for the month",
                "frequency": "monthly",
                "typical_target": "10-15% MoM growth for early-stage, 3-5% for mature",
            },
            {
                "name": "Gross Margin",
                "measurement_method": "(Revenue - COGS) / Revenue x 100",
                "frequency": "monthly",
                "typical_target": "50-70% for services, 40-60% for SaaS, varies by industry",
            },
            {
                "name": "Net Profit Margin",
                "measurement_method": "Net Income / Revenue x 100",
                "frequency": "monthly",
                "typical_target": "10-20% for healthy businesses",
            },
            {
                "name": "Cash Runway",
                "measurement_method": "Cash Reserves / Monthly Burn Rate",
                "frequency": "monthly",
                "typical_target": "12+ months",
            },
            {
                "name": "Revenue Growth Rate",
                "measurement_method": "(Current Period Revenue - Prior Period) / Prior Period x 100",
                "frequency": "monthly",
                "typical_target": "Depends on stage and industry",
            },
        ],
    },
    "customer": {
        "label": "Customer KPIs",
        "kpis": [
            {
                "name": "Customer Acquisition Cost (CAC)",
                "measurement_method": "Total Sales & Marketing Spend / New Customers Acquired",
                "frequency": "monthly",
                "typical_target": "LTV:CAC ratio of 3:1 or better",
            },
            {
                "name": "Customer Lifetime Value (LTV)",
                "measurement_method": "Avg Revenue per Customer x Gross Margin x Avg Lifespan",
                "frequency": "quarterly",
                "typical_target": "3x+ CAC",
            },
            {
                "name": "Customer Churn Rate",
                "measurement_method": "Customers Lost / Starting Customers x 100",
                "frequency": "monthly",
                "typical_target": "<5% monthly, <15% annually",
            },
            {
                "name": "Net Promoter Score (NPS)",
                "measurement_method": "Survey: % Promoters (9-10) minus % Detractors (0-6)",
                "frequency": "quarterly",
                "typical_target": "50+ is excellent, 70+ is world-class",
            },
            {
                "name": "Customer Satisfaction (CSAT)",
                "measurement_method": "Post-interaction survey (1-5 or 1-10 scale)",
                "frequency": "ongoing",
                "typical_target": "4.0+ out of 5, or 80%+",
            },
        ],
    },
    "sales_marketing": {
        "label": "Sales & Marketing KPIs",
        "kpis": [
            {
                "name": "Lead Conversion Rate",
                "measurement_method": "Customers / Total Leads x 100",
                "frequency": "monthly",
                "typical_target": "2-5% for B2B, varies by channel",
            },
            {
                "name": "Sales Cycle Length",
                "measurement_method": "Average days from first contact to closed deal",
                "frequency": "monthly",
                "typical_target": "Industry-dependent; track trend over time",
            },
            {
                "name": "Cost Per Lead (CPL)",
                "measurement_method": "Marketing Spend / Total Leads Generated",
                "frequency": "monthly",
                "typical_target": "Varies by industry and channel",
            },
            {
                "name": "Pipeline Value",
                "measurement_method": "Sum of expected value of all deals in pipeline",
                "frequency": "weekly",
                "typical_target": "3-5x monthly revenue target",
            },
            {
                "name": "Win Rate",
                "measurement_method": "Closed Won / Total Opportunities x 100",
                "frequency": "monthly",
                "typical_target": "20-30% for B2B, higher for warm leads",
            },
        ],
    },
    "operations": {
        "label": "Operations KPIs",
        "kpis": [
            {
                "name": "Employee Utilization Rate",
                "measurement_method": "Billable Hours / Total Available Hours x 100",
                "frequency": "weekly",
                "typical_target": "70-85% for service firms",
            },
            {
                "name": "On-Time Delivery Rate",
                "measurement_method": "Projects Delivered on Time / Total Projects x 100",
                "frequency": "monthly",
                "typical_target": "90%+",
            },
            {
                "name": "Revenue Per Employee",
                "measurement_method": "Annual Revenue / Full-Time Employees",
                "frequency": "quarterly",
                "typical_target": "$100K-$300K depending on industry",
            },
            {
                "name": "Process Automation Rate",
                "measurement_method": "Automated Processes / Total Processes x 100",
                "frequency": "quarterly",
                "typical_target": "Increase by 10-20% annually",
            },
            {
                "name": "Customer Support Response Time",
                "measurement_method": "Median time from ticket creation to first response",
                "frequency": "daily",
                "typical_target": "<4 hours for email, <1 hour for chat",
            },
        ],
    },
    "team": {
        "label": "Team & Culture KPIs",
        "kpis": [
            {
                "name": "Employee Turnover Rate",
                "measurement_method": "Employees Departed / Average Headcount x 100",
                "frequency": "quarterly",
                "typical_target": "<15% annually",
            },
            {
                "name": "Employee Engagement Score",
                "measurement_method": "Anonymous survey composite score (1-10)",
                "frequency": "quarterly",
                "typical_target": "7.5+ out of 10",
            },
            {
                "name": "Training Completion Rate",
                "measurement_method": "Completed Trainings / Assigned Trainings x 100",
                "frequency": "monthly",
                "typical_target": "90%+",
            },
            {
                "name": "Time to Hire",
                "measurement_method": "Average days from job posting to accepted offer",
                "frequency": "quarterly",
                "typical_target": "30-45 days",
            },
            {
                "name": "Internal Promotion Rate",
                "measurement_method": "Promotions from Within / Total Promotions x 100",
                "frequency": "annually",
                "typical_target": "50%+",
            },
        ],
    },
    "growth": {
        "label": "Growth KPIs",
        "kpis": [
            {
                "name": "Net Revenue Retention (NRR)",
                "measurement_method": "(Starting MRR + Expansion - Contraction - Churn) / Starting MRR x 100",
                "frequency": "monthly",
                "typical_target": "110%+ for SaaS, 100%+ for services",
            },
            {
                "name": "Market Share",
                "measurement_method": "Company Revenue / Total Market Revenue x 100",
                "frequency": "annually",
                "typical_target": "Track growth trend; target depends on market",
            },
            {
                "name": "New Market Penetration",
                "measurement_method": "Revenue from new markets / Total Revenue x 100",
                "frequency": "quarterly",
                "typical_target": "Aligned with expansion strategy",
            },
            {
                "name": "Product Adoption Rate",
                "measurement_method": "Active Users of Feature / Total Users x 100",
                "frequency": "monthly",
                "typical_target": "60%+ for core features",
            },
            {
                "name": "Referral Rate",
                "measurement_method": "New Customers from Referrals / Total New Customers x 100",
                "frequency": "monthly",
                "typical_target": "20-40% is strong",
            },
        ],
    },
}


@dataclass
class KPIDefinition:
    """A fully-defined KPI with context and tracking plan."""

    name: str
    description: str = ""
    formula: str = ""
    current_value: str = ""
    target_value: str = ""
    stretch_target: str = ""
    measurement_method: str = ""
    data_source: str = ""
    frequency: str = ""
    owner: str = ""
    related_recommendation: str = ""
    notes: str = ""

    def to_kpi_model(self) -> KPI:
        """Convert to the standard KPI model object."""
        return KPI(
            name=self.name,
            current_value=self.current_value,
            target_value=self.target_value,
            measurement_method=self.measurement_method,
            frequency=self.frequency,
        )


class KPIDefinerSkill:
    """Defines measurable KPIs for business recommendations and domains.

    Provides domain-specific KPI templates, maps recommendations to
    appropriate metrics, and generates prompts for the LLM to define
    custom KPIs with targets and measurement plans.
    """

    # ------------------------------------------------------------------
    # Prompt generation
    # ------------------------------------------------------------------

    def get_prompt(
        self,
        recommendations: list[Recommendation],
        domains: Optional[list[str]] = None,
    ) -> str:
        """Return a prompt for the LLM to define KPIs for recommendations.

        Args:
            recommendations: List of recommendations needing KPIs.
            domains: Optional list of KPI domains to focus on.

        Returns:
            A structured KPI definition prompt.
        """
        rec_text = self._format_recommendations(recommendations)
        domain_text = ""
        if domains:
            templates = self._get_domain_templates(domains)
            domain_text = (
                "\nRELEVANT KPI TEMPLATES (use as starting points):\n"
                + self._format_templates(templates)
            )

        return (
            "You are a business metrics expert. Define specific, measurable KPIs "
            "for each recommendation below.\n\n"
            "RECOMMENDATIONS:\n\n"
            f"{rec_text}\n"
            f"{domain_text}\n\n"
            "For each recommendation, define 2-4 KPIs with:\n"
            "1. KPI Name - Clear, specific metric name\n"
            "2. Formula/Calculation - How to compute it\n"
            "3. Current Value - Best estimate of current performance\n"
            "4. Target Value - Realistic target to achieve\n"
            "5. Stretch Target - Ambitious goal\n"
            "6. Measurement Method - How to collect the data\n"
            "7. Data Source - Where the data comes from\n"
            "8. Tracking Frequency - How often to measure\n"
            "9. Owner - Who is responsible for tracking\n"
            "10. Leading vs Lagging - Is this a predictor or outcome metric?\n\n"
            "GUIDELINES:\n"
            "- Every KPI must be specific and quantifiable (avoid vague metrics)\n"
            "- Include both leading indicators (predictive) and lagging indicators (outcomes)\n"
            "- Targets should be achievable within 6-12 months\n"
            "- Each recommendation should have at least one leading and one lagging KPI\n"
        )

    def format_context(
        self, kpi_definitions: list[KPIDefinition]
    ) -> str:
        """Format KPI definitions as a context block.

        Args:
            kpi_definitions: List of defined KPIs.

        Returns:
            A formatted context string.
        """
        lines = ["DEFINED KPIs:"]
        for kpi in kpi_definitions:
            lines.append(f"\n  {kpi.name}")
            if kpi.formula:
                lines.append(f"    Formula: {kpi.formula}")
            lines.append(f"    Current: {kpi.current_value or 'TBD'}")
            lines.append(f"    Target: {kpi.target_value or 'TBD'}")
            lines.append(f"    Frequency: {kpi.frequency or 'TBD'}")
            if kpi.owner:
                lines.append(f"    Owner: {kpi.owner}")
            if kpi.related_recommendation:
                lines.append(f"    For: {kpi.related_recommendation}")
        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Template access
    # ------------------------------------------------------------------

    def get_domains(self) -> list[str]:
        """Return all available KPI domain keys."""
        return list(KPI_TEMPLATES.keys())

    def get_domain_label(self, domain: str) -> str:
        """Return the human-readable label for a KPI domain."""
        tmpl = KPI_TEMPLATES.get(domain)
        if not tmpl:
            raise ValueError(f"Unknown domain: {domain}")
        return tmpl["label"]

    def get_domain_kpis(self, domain: str) -> list[dict]:
        """Return the KPI templates for a specific domain.

        Args:
            domain: One of the KPI_TEMPLATES keys.

        Returns:
            List of KPI template dicts.

        Raises:
            ValueError: If domain is not recognized.
        """
        tmpl = KPI_TEMPLATES.get(domain)
        if not tmpl:
            raise ValueError(
                f"Unknown domain '{domain}'. "
                f"Valid domains: {', '.join(KPI_TEMPLATES.keys())}"
            )
        return tmpl["kpis"]

    def get_all_templates_flat(self) -> list[dict]:
        """Return every KPI template with its domain as a flat list.

        Returns:
            List of dicts with 'domain', 'label', and KPI fields.
        """
        result = []
        for domain, tmpl in KPI_TEMPLATES.items():
            for kpi in tmpl["kpis"]:
                result.append(
                    {"domain": domain, "label": tmpl["label"], **kpi}
                )
        return result

    # ------------------------------------------------------------------
    # KPI generation helpers
    # ------------------------------------------------------------------

    def suggest_kpis_for_recommendation(
        self, recommendation: Recommendation
    ) -> list[KPIDefinition]:
        """Suggest KPIs based on a recommendation's content and priority.

        Uses keyword matching to select relevant KPI templates.

        Args:
            recommendation: The recommendation to define KPIs for.

        Returns:
            List of suggested KPIDefinition objects.
        """
        text = f"{recommendation.title} {recommendation.description}".lower()

        suggested: list[KPIDefinition] = []
        seen_names: set[str] = set()

        # Match against all templates
        for domain, tmpl in KPI_TEMPLATES.items():
            domain_keywords = self._domain_keywords(domain)
            if any(kw in text for kw in domain_keywords):
                for kpi_tmpl in tmpl["kpis"][:2]:  # take top 2 from matching domain
                    if kpi_tmpl["name"] not in seen_names:
                        seen_names.add(kpi_tmpl["name"])
                        suggested.append(
                            KPIDefinition(
                                name=kpi_tmpl["name"],
                                measurement_method=kpi_tmpl["measurement_method"],
                                frequency=kpi_tmpl["frequency"],
                                related_recommendation=recommendation.title,
                                notes=f"Typical target: {kpi_tmpl['typical_target']}",
                            )
                        )

        # If no match, add generic KPIs
        if not suggested:
            suggested.append(
                KPIDefinition(
                    name="Implementation Completion",
                    measurement_method="Completed milestones / Total milestones x 100",
                    frequency="weekly",
                    related_recommendation=recommendation.title,
                    notes="Track progress toward full implementation",
                )
            )
            suggested.append(
                KPIDefinition(
                    name="Measurable Outcome",
                    measurement_method="Define based on recommendation's expected impact",
                    frequency="monthly",
                    related_recommendation=recommendation.title,
                    notes="Customize to match the specific desired outcome",
                )
            )

        return suggested

    def define_kpis_for_reports(
        self, reports: list[AgentReport]
    ) -> list[KPIDefinition]:
        """Generate KPI definitions for all recommendations across reports.

        Args:
            reports: List of agent reports.

        Returns:
            De-duplicated list of KPIDefinition objects.
        """
        all_definitions: list[KPIDefinition] = []
        seen: set[str] = set()

        for report in reports:
            for rec in report.recommendations:
                kpis = self.suggest_kpis_for_recommendation(rec)
                for kpi in kpis:
                    if kpi.name not in seen:
                        seen.add(kpi.name)
                        all_definitions.append(kpi)

        return all_definitions

    def to_kpi_models(self, definitions: list[KPIDefinition]) -> list[KPI]:
        """Convert KPIDefinition objects to standard KPI model objects.

        Args:
            definitions: List of KPI definitions.

        Returns:
            List of KPI model objects.
        """
        return [d.to_kpi_model() for d in definitions]

    # ------------------------------------------------------------------
    # Markdown output
    # ------------------------------------------------------------------

    def format_kpis_markdown(self, definitions: list[KPIDefinition]) -> str:
        """Render KPI definitions as a Markdown table.

        Args:
            definitions: List of KPI definitions.

        Returns:
            Markdown table string.
        """
        lines = [
            "## KPI Dashboard\n",
            "| KPI | Current | Target | Frequency | Owner | Recommendation |",
            "|-----|---------|--------|-----------|-------|---------------|",
        ]
        for d in definitions:
            lines.append(
                f"| {d.name} | {d.current_value or 'TBD'} | "
                f"{d.target_value or 'TBD'} | {d.frequency} | "
                f"{d.owner or 'TBD'} | {d.related_recommendation or '-'} |"
            )
        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _domain_keywords(self, domain: str) -> list[str]:
        """Return keywords that indicate relevance to a KPI domain."""
        keyword_map = {
            "financial": [
                "revenue", "profit", "margin", "cost", "cash", "financial",
                "budget", "expense", "pricing", "roi",
            ],
            "customer": [
                "customer", "client", "churn", "retention", "satisfaction",
                "nps", "feedback", "loyalty", "lifetime",
            ],
            "sales_marketing": [
                "sales", "marketing", "lead", "conversion", "pipeline",
                "campaign", "brand", "advertising", "funnel", "prospect",
            ],
            "operations": [
                "process", "efficiency", "automation", "delivery", "quality",
                "support", "operations", "workflow", "productivity", "sop",
            ],
            "team": [
                "team", "employee", "hire", "talent", "culture", "training",
                "turnover", "engagement", "hr", "staff",
            ],
            "growth": [
                "growth", "scale", "expansion", "market share", "new market",
                "product launch", "adoption", "referral", "retention",
            ],
        }
        return keyword_map.get(domain, [])

    def _format_recommendations(self, recommendations: list[Recommendation]) -> str:
        """Format recommendations for the prompt."""
        lines: list[str] = []
        for i, rec in enumerate(recommendations, 1):
            lines.append(f"{i}. {rec.title} [{rec.priority.value.upper()}]")
            lines.append(f"   {rec.description}")
            if rec.estimated_impact:
                lines.append(f"   Expected Impact: {rec.estimated_impact}")
            if rec.kpis:
                lines.append(f"   Existing KPIs: {', '.join(rec.kpis)}")
            lines.append("")
        return "\n".join(lines)

    def _get_domain_templates(self, domains: list[str]) -> dict[str, dict]:
        """Get templates for specified domains."""
        result = {}
        for d in domains:
            if d in KPI_TEMPLATES:
                result[d] = KPI_TEMPLATES[d]
        return result

    def _format_templates(self, templates: dict[str, dict]) -> str:
        """Format KPI templates for inclusion in a prompt."""
        lines: list[str] = []
        for domain, tmpl in templates.items():
            lines.append(f"\n{tmpl['label']}:")
            for kpi in tmpl["kpis"]:
                lines.append(
                    f"  - {kpi['name']}: {kpi['measurement_method']} "
                    f"(typical: {kpi['typical_target']})"
                )
        return "\n".join(lines)
