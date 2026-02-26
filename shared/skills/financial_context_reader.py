"""Financial Context Reader Skill - Parses Financial Context Documents.

Reads and parses Financial Context Documents (structured text or Markdown)
to extract financial metrics relevant to specific agents. Provides methods
to find, parse, and present financial data in agent-consumable formats.
"""

from __future__ import annotations

import logging
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional, Union

from config.settings import OUTPUT_DIR
from models.financial_profile import (
    FinancialProfile,
    RevenueStream,
    Expense,
    ExpenseCategory,
    ExpensePriority,
    FinancialRatios,
    ClientRevenue,
)

logger = logging.getLogger(__name__)


@dataclass
class ExtractedMetric:
    """A single financial metric extracted from a document."""

    name: str
    value: str
    numeric_value: Optional[float] = None
    section: str = ""
    confidence: str = "medium"  # high, medium, low
    notes: str = ""


@dataclass
class FinancialContextSummary:
    """Summary of extracted financial context for a specific agent."""

    agent_name: str
    relevant_metrics: list[ExtractedMetric] = field(default_factory=list)
    relevant_sections: list[str] = field(default_factory=list)
    key_insights: list[str] = field(default_factory=list)
    data_gaps: list[str] = field(default_factory=list)


# ---------------------------------------------------------------------------
# Agent-to-metric relevance mapping
# ---------------------------------------------------------------------------

AGENT_METRIC_MAP = {
    "business_overview": [
        "annual_revenue", "revenue_streams", "revenue_growth",
        "business_model", "pricing_model",
    ],
    "financial_health": [
        "annual_revenue", "annual_expenses", "profit", "margins",
        "cash_reserves", "debt", "ratios", "break_even", "burn_rate",
        "accounts_receivable", "accounts_payable",
    ],
    "customer_intelligence": [
        "average_revenue_per_customer", "ltv", "cac", "churn",
        "top_clients", "revenue_concentration", "customer_count",
    ],
    "competitive_analysis": [
        "pricing_model", "margins", "market_share", "deal_size",
    ],
    "talent_team": [
        "revenue_per_employee", "hiring_budget", "payroll",
        "team_size", "contractor_costs",
    ],
    "sop": [
        "operational_costs", "software_costs", "process_costs",
    ],
    "operations_efficiency": [
        "operational_costs", "software_costs", "process_costs",
        "utilization", "capacity",
    ],
    "product_service_development": [
        "revenue_streams", "margins_by_offering", "r_and_d_budget",
        "product_costs",
    ],
    "revenue_model": [
        "revenue_streams", "pricing_model", "deal_size", "margins",
        "revenue_growth", "recurring_revenue",
    ],
    "sales_marketing": [
        "marketing_budget", "cac", "pipeline_value", "conversion_rate",
        "cost_per_lead", "sales_cycle",
    ],
    "scaling": [
        "growth_budget", "runway", "revenue_growth", "capacity",
        "investment_capacity",
    ],
    "risk_compliance": [
        "revenue_concentration", "cash_reserves", "debt", "insurance",
        "regulatory_costs",
    ],
    "strategic_synthesis": [
        "annual_revenue", "profit", "margins", "growth", "runway",
        "revenue_concentration", "investment_capacity",
    ],
}


class FinancialContextReaderSkill:
    """Parses Financial Context Documents and extracts agent-relevant metrics.

    Reads structured financial documents (Markdown, text, or key-value
    formats) and extracts the specific metrics each agent needs for its
    analysis. Handles currency parsing, percentage extraction, and
    section-based filtering.
    """

    # ------------------------------------------------------------------
    # Prompt generation
    # ------------------------------------------------------------------

    def get_prompt(self, agent_name: str) -> str:
        """Return a prompt for the LLM to extract financial context for an agent.

        Args:
            agent_name: The agent requesting financial context.

        Returns:
            A structured extraction prompt.
        """
        relevant_metrics = AGENT_METRIC_MAP.get(agent_name, [])
        metrics_text = "\n".join(f"  - {m}" for m in relevant_metrics)

        return (
            f"Extract the financial data relevant to the {agent_name.replace('_', ' ')} "
            "analysis from the provided Financial Context Document.\n\n"
            "RELEVANT METRICS TO EXTRACT:\n"
            f"{metrics_text}\n\n"
            "For each metric found:\n"
            "1. Provide the exact value from the document\n"
            "2. Note which section it came from\n"
            "3. Flag any inconsistencies or data quality issues\n"
            "4. List any related metrics that provide context\n\n"
            "Also identify:\n"
            "- Key financial insights relevant to this analysis domain\n"
            "- Data gaps (important metrics that are missing)\n"
            "- Financial red flags or notable patterns\n\n"
            "Format as structured data for agent consumption."
        )

    def format_context(
        self,
        summary: FinancialContextSummary,
    ) -> str:
        """Format an extracted summary as a context block for an agent.

        Args:
            summary: The extracted financial context summary.

        Returns:
            A formatted context string.
        """
        lines = [
            f"FINANCIAL CONTEXT FOR {summary.agent_name.upper().replace('_', ' ')}:",
        ]

        if summary.relevant_metrics:
            lines.append("\nExtracted Metrics:")
            for m in summary.relevant_metrics:
                line = f"  {m.name}: {m.value}"
                if m.confidence != "high":
                    line += f" (confidence: {m.confidence})"
                lines.append(line)

        if summary.key_insights:
            lines.append("\nKey Insights:")
            for insight in summary.key_insights:
                lines.append(f"  - {insight}")

        if summary.data_gaps:
            lines.append("\nData Gaps:")
            for gap in summary.data_gaps:
                lines.append(f"  - {gap}")

        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Document reading
    # ------------------------------------------------------------------

    def read_document(self, file_path: Union[str, Path]) -> str:
        """Read a Financial Context Document from disk.

        Args:
            file_path: Path to the document file.

        Returns:
            The document content as a string.

        Raises:
            FileNotFoundError: If the file does not exist.
            IOError: If the file cannot be read.
        """
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"Financial context document not found: {path}")

        try:
            return path.read_text(encoding="utf-8")
        except Exception as exc:
            raise IOError(f"Failed to read financial context document: {exc}") from exc

    def find_document(self, client_name: str) -> Optional[Path]:
        """Search for a Financial Context Document in the client's directory.

        Looks for files matching common naming patterns.

        Args:
            client_name: Client folder name.

        Returns:
            Path to the document, or None if not found.
        """
        client_dir = OUTPUT_DIR / client_name
        if not client_dir.exists():
            return None

        # Search patterns
        patterns = [
            "financial_context.*",
            "financial-context.*",
            "financial_data.*",
            "financials.*",
            "Financial Context*",
            "Financial_Context*",
        ]

        for pattern in patterns:
            matches = list(client_dir.glob(pattern))
            if matches:
                return matches[0]

            # Also check subdirectories
            matches = list(client_dir.glob(f"**/{pattern}"))
            if matches:
                return matches[0]

        return None

    # ------------------------------------------------------------------
    # Extraction methods
    # ------------------------------------------------------------------

    def extract_metrics(self, document_text: str) -> list[ExtractedMetric]:
        """Extract all financial metrics from a document.

        Parses the document for currency values, percentages, ratios,
        and labeled financial data.

        Args:
            document_text: The raw document text.

        Returns:
            List of ExtractedMetric objects.
        """
        metrics: list[ExtractedMetric] = []
        current_section = ""

        for line in document_text.split("\n"):
            stripped = line.strip()
            if not stripped:
                continue

            # Track section headers
            if stripped.startswith("#") or stripped.endswith(":"):
                current_section = stripped.lstrip("#").strip().rstrip(":")
                continue

            # Look for key-value patterns
            extracted = self._parse_metric_line(stripped, current_section)
            if extracted:
                metrics.append(extracted)

        return metrics

    def extract_for_agent(
        self,
        document_text: str,
        agent_name: str,
    ) -> FinancialContextSummary:
        """Extract metrics relevant to a specific agent.

        Args:
            document_text: The raw document text.
            agent_name: The agent requesting data.

        Returns:
            FinancialContextSummary with filtered, relevant data.
        """
        all_metrics = self.extract_metrics(document_text)
        relevant_keywords = AGENT_METRIC_MAP.get(agent_name, [])

        relevant_metrics: list[ExtractedMetric] = []
        for metric in all_metrics:
            metric_key = metric.name.lower().replace(" ", "_")
            section_key = metric.section.lower().replace(" ", "_")

            for keyword in relevant_keywords:
                if keyword in metric_key or keyword in section_key:
                    relevant_metrics.append(metric)
                    break

        # Identify data gaps
        data_gaps = self._identify_gaps(relevant_metrics, relevant_keywords)

        return FinancialContextSummary(
            agent_name=agent_name,
            relevant_metrics=relevant_metrics,
            data_gaps=data_gaps,
        )

    def build_financial_profile(
        self, document_text: str
    ) -> FinancialProfile:
        """Build a FinancialProfile from a Financial Context Document.

        Attempts to populate as many fields as possible from the document.

        Args:
            document_text: The raw document text.

        Returns:
            A populated FinancialProfile (fields left as None if not found).
        """
        metrics = self.extract_metrics(document_text)
        metric_map = {m.name.lower(): m for m in metrics}

        profile = FinancialProfile()

        # Revenue
        for key in ["annual revenue", "total annual revenue", "yearly revenue"]:
            if key in metric_map and metric_map[key].numeric_value is not None:
                profile.annual_revenue = metric_map[key].numeric_value
                break

        for key in ["monthly revenue", "total monthly revenue"]:
            if key in metric_map and metric_map[key].numeric_value is not None:
                profile.monthly_revenue = metric_map[key].numeric_value
                break

        # Expenses
        for key in ["annual expenses", "total annual expenses", "yearly expenses"]:
            if key in metric_map and metric_map[key].numeric_value is not None:
                profile.annual_expenses = metric_map[key].numeric_value
                break

        for key in ["monthly expenses", "total monthly expenses", "monthly burn rate", "burn rate"]:
            if key in metric_map and metric_map[key].numeric_value is not None:
                val = metric_map[key].numeric_value
                if "burn" in key:
                    profile.monthly_burn_rate = val
                else:
                    profile.monthly_expenses = val
                break

        # Profit
        for key in ["annual profit", "net income", "net profit"]:
            if key in metric_map and metric_map[key].numeric_value is not None:
                profile.annual_profit = metric_map[key].numeric_value
                break

        # Margins
        for key in ["gross margin", "gross margin %", "gross margin pct"]:
            if key in metric_map and metric_map[key].numeric_value is not None:
                profile.gross_margin_pct = metric_map[key].numeric_value
                break

        for key in ["profit margin", "net margin", "net margin %"]:
            if key in metric_map and metric_map[key].numeric_value is not None:
                profile.profit_margin_pct = metric_map[key].numeric_value
                break

        # Cash
        for key in ["cash reserves", "cash on hand", "cash balance"]:
            if key in metric_map and metric_map[key].numeric_value is not None:
                profile.cash_reserves = metric_map[key].numeric_value
                break

        # Growth
        for key in ["revenue growth", "revenue growth rate", "growth rate"]:
            if key in metric_map and metric_map[key].numeric_value is not None:
                profile.revenue_growth_rate_pct = metric_map[key].numeric_value
                break

        # Deal size
        for key in ["average deal size", "avg deal size", "average contract value"]:
            if key in metric_map and metric_map[key].numeric_value is not None:
                profile.average_deal_size = metric_map[key].numeric_value
                break

        # Debt
        for key in ["total debt", "outstanding debt", "debt balance"]:
            if key in metric_map and metric_map[key].numeric_value is not None:
                profile.total_debt = metric_map[key].numeric_value
                break

        # Ratios
        ratios = FinancialRatios()
        has_ratios = False

        for key in ["cac", "customer acquisition cost"]:
            if key in metric_map and metric_map[key].numeric_value is not None:
                ratios.cac = metric_map[key].numeric_value
                has_ratios = True
                break

        for key in ["ltv", "lifetime value", "customer lifetime value"]:
            if key in metric_map and metric_map[key].numeric_value is not None:
                ratios.ltv = metric_map[key].numeric_value
                has_ratios = True
                break

        for key in ["revenue per employee"]:
            if key in metric_map and metric_map[key].numeric_value is not None:
                ratios.revenue_per_employee = metric_map[key].numeric_value
                has_ratios = True
                break

        if has_ratios:
            if ratios.ltv and ratios.cac and ratios.cac > 0:
                ratios.ltv_to_cac_ratio = ratios.ltv / ratios.cac
            profile.ratios = ratios

        return profile

    # ------------------------------------------------------------------
    # Get metrics relevant to agent domain
    # ------------------------------------------------------------------

    def get_agent_metric_keys(self, agent_name: str) -> list[str]:
        """Return the metric keywords relevant to a specific agent.

        Args:
            agent_name: The agent identifier.

        Returns:
            List of metric keyword strings.
        """
        return AGENT_METRIC_MAP.get(agent_name, [])

    def get_all_agent_mappings(self) -> dict[str, list[str]]:
        """Return the full agent-to-metric mapping."""
        return dict(AGENT_METRIC_MAP)

    # ------------------------------------------------------------------
    # Internal parsing helpers
    # ------------------------------------------------------------------

    def _parse_metric_line(
        self, line: str, section: str
    ) -> Optional[ExtractedMetric]:
        """Parse a single line for financial metric data.

        Recognizes patterns like:
            "Revenue: $500,000"
            "Gross Margin: 45%"
            "LTV:CAC Ratio: 3.2x"
            "- Annual Revenue: $1,200,000"

        Args:
            line: The line to parse.
            section: Current document section.

        Returns:
            ExtractedMetric if a metric is found, else None.
        """
        # Clean up list markers
        cleaned = re.sub(r"^[-*]\s+", "", line).strip()

        # Try key: value pattern
        kv_match = re.match(r"^(.+?):\s*(.+)$", cleaned)
        if not kv_match:
            return None

        name = kv_match.group(1).strip()
        value_str = kv_match.group(2).strip()

        # Skip if name is too long (probably a sentence, not a metric)
        if len(name) > 60:
            return None

        # Extract numeric value
        numeric = self._parse_numeric(value_str)

        return ExtractedMetric(
            name=name,
            value=value_str,
            numeric_value=numeric,
            section=section,
            confidence="high" if numeric is not None else "medium",
        )

    def _parse_numeric(self, value: str) -> Optional[float]:
        """Extract a numeric value from a string.

        Handles:
            "$1,234,567.89" -> 1234567.89
            "45.2%" -> 45.2
            "3.2x" -> 3.2
            "1.5M" -> 1500000
            "250K" -> 250000

        Args:
            value: The value string.

        Returns:
            Float value or None if not parseable.
        """
        cleaned = value.strip()

        # Remove leading $
        cleaned = re.sub(r"^\$\s*", "", cleaned)

        # Handle multiplier suffixes (before removing other chars)
        multiplier = 1.0
        if cleaned.upper().endswith("M"):
            multiplier = 1_000_000
            cleaned = cleaned[:-1]
        elif cleaned.upper().endswith("K"):
            multiplier = 1_000
            cleaned = cleaned[:-1]
        elif cleaned.upper().endswith("B"):
            multiplier = 1_000_000_000
            cleaned = cleaned[:-1]

        # Remove trailing % or x
        cleaned = re.sub(r"[%x]$", "", cleaned, flags=re.IGNORECASE)

        # Remove commas
        cleaned = cleaned.replace(",", "")

        # Try to parse as float
        try:
            return float(cleaned) * multiplier
        except (ValueError, TypeError):
            return None

    def _identify_gaps(
        self,
        found_metrics: list[ExtractedMetric],
        expected_keywords: list[str],
    ) -> list[str]:
        """Identify expected metrics that were not found in the document.

        Args:
            found_metrics: Metrics that were found.
            expected_keywords: Keywords for expected metrics.

        Returns:
            List of gap descriptions.
        """
        found_keys = set()
        for m in found_metrics:
            found_keys.add(m.name.lower().replace(" ", "_"))
            found_keys.add(m.section.lower().replace(" ", "_"))

        gaps: list[str] = []
        for keyword in expected_keywords:
            if not any(keyword in key for key in found_keys):
                gaps.append(
                    f"Missing data for '{keyword.replace('_', ' ')}'"
                )

        return gaps
