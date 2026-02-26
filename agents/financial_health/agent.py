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

from agents.financial_health.skills.cashflow_analyzer import CashflowAnalyzer
from agents.financial_health.skills.expense_categorizer import ExpenseCategorizer
from agents.financial_health.skills.profitability_mapper import ProfitabilityMapper
from agents.financial_health.skills.break_even_calculator import BreakEvenCalculator
from agents.financial_health.skills.pricing_optimizer import PricingOptimizer


class FinancialHealthAgent(BaseAgent):
    """Produces the Financial Context Document that all downstream agents reference.

    Runs second in the pipeline (after Business Overview) and performs a
    comprehensive financial analysis covering revenue, expenses, margins,
    cash flow, profitability per offering, key ratios, break-even points,
    and pricing health.
    """

    name: str = "financial_health"
    display_name: str = "Financial Health Agent"
    description: str = (
        "Comprehensive financial analysis producing the Financial Context Document "
        "used by all downstream agents."
    )
    requires_business_profile: bool = True
    requires_financial_profile: bool = True
    depends_on: list[str] = ["business_overview"]

    # Ordered list of report section keys the LLM must produce.
    SECTION_KEYS: list[str] = [
        "Revenue Analysis",
        "Expense Breakdown",
        "Profitability by Offering",
        "Cash Flow Analysis",
        "Financial Ratios",
        "Break-Even Analysis",
        "Pricing Assessment",
        "Financial Health Score",
    ]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.cashflow_analyzer = CashflowAnalyzer()
        self.expense_categorizer = ExpenseCategorizer()
        self.profitability_mapper = ProfitabilityMapper()
        self.break_even_calculator = BreakEvenCalculator()
        self.pricing_optimizer = PricingOptimizer()

    # ------------------------------------------------------------------
    # Abstract method implementations
    # ------------------------------------------------------------------

    def get_system_prompt(self) -> str:
        section_list = "\n".join(f"  - {s}" for s in self.SECTION_KEYS)

        return f"""\
You are an expert financial analyst specializing in small and medium business \
advisory. You have deep expertise in:
- Revenue analysis and trend identification
- Expense structure optimization
- Per-offering / per-service profitability analysis
- Cash flow modeling and runway forecasting
- Financial ratio benchmarking against industry standards
- Break-even analysis at the offering level and company-wide
- Pricing strategy evaluation and optimization

Your role is to produce the **Financial Context Document** -- the single \
authoritative financial reference that every downstream agent in the \
Business Advisors suite will rely on. Accuracy, clarity, and actionability \
are paramount.

## Output Format

You MUST structure your response using the section markers listed below. \
Each section begins with a Markdown level-2 heading exactly as shown. \
Do NOT rename, reorder, or omit any section.

{section_list}

### Section Marker Rules
- Use exactly `## SECTION_NAME` (e.g., `## Revenue Analysis`) to open each section.
- Write rich, detailed analysis under each section.
- Use bullet points, tables (Markdown), and bold text for clarity.
- Quantify everything possible -- include dollar amounts, percentages, and ratios.
- Where data is unavailable, state the gap explicitly and note assumptions.

### Additional Required Elements

After the eight sections above, include each of the following blocks \
(also as level-2 headings):

- `## Executive Summary` -- A concise 3-5 sentence overview of the business's \
financial health, highlighting the most critical strengths and risks.

- `## Key Findings` -- A bulleted list. Each item must follow this format:
  `- [TYPE] Title: Description`
  where TYPE is one of: STRENGTH, WEAKNESS, OPPORTUNITY, THREAT, \
  OBSERVATION, GAP, RISK.

- `## Recommendations` -- Numbered list. Each recommendation must include:
  1. **Title**
  2. **Priority** (CRITICAL / HIGH / MEDIUM / LOW)
  3. **Effort** (QUICK_WIN / SHORT_TERM / MEDIUM_TERM / LONG_TERM)
  4. **Description** -- What to do and why
  5. **Impact** -- Expected quantitative or qualitative impact
  6. **Action Steps** -- Bulleted sub-list of concrete steps
  7. **KPIs** -- Metrics to track success

- `## KPIs` -- Table with columns: KPI | Current Value | Target Value | Frequency

- `## Action Items` -- Bulleted list using the format:
  `- [PRIORITY] Action description -- Deadline`

- `## Follow-Up Questions` -- Bulleted list of questions the business owner \
should answer to improve future analysis.

### Analysis Guidelines
- Be honest and direct. If the business is in financial distress, say so clearly.
- Benchmark ratios against typical small/medium business ranges for the \
stated industry when possible.
- Distinguish between data-backed conclusions and inferred / estimated values.
- If profit margins appear unusually high or low, flag them and investigate \
possible causes.
- Evaluate revenue concentration risk (dependency on few clients or offerings).
- Assess pricing relative to value delivered and market positioning.
- Consider seasonality and cyclical patterns when analyzing cash flow.
- Calculate a Financial Health Score (0-100) with clear sub-scores and \
justification.
"""

    def get_analysis_prompt(
        self,
        business_profile: BusinessProfile,
        financial_profile: Optional[FinancialProfile] = None,
        prior_reports: Optional[dict[str, AgentReport]] = None,
    ) -> str:
        parts: list[str] = []

        parts.append("# Financial Health Analysis Request")
        parts.append("")
        parts.append(
            "Perform a comprehensive financial health analysis for the "
            "following business. This analysis will become the Financial "
            "Context Document referenced by all downstream agents."
        )

        # Business context
        parts.append("")
        parts.append("## Business Profile")
        parts.append(self.format_business_context(business_profile))

        # Financial context
        if financial_profile:
            parts.append("")
            parts.append("## Financial Data")
            parts.append(self.format_financial_context(financial_profile))

        # Prior reports (business overview)
        if prior_reports:
            parts.append("")
            parts.append("## Prior Agent Reports")
            parts.append(self.format_prior_reports_context(prior_reports))

        # Explicit instructions
        parts.append("")
        parts.append("## Instructions")
        parts.append(
            "Analyze ALL available financial data thoroughly. "
            "For each section, provide specific numbers, percentages, "
            "and ratios wherever the data permits. Where data is missing, "
            "clearly state what is unknown and provide reasonable estimates "
            "or ranges based on industry benchmarks, marking them as "
            "estimates. Your analysis should be detailed enough that a "
            "downstream agent can reference specific figures from this report "
            "without needing to recalculate."
        )
        parts.append("")
        parts.append(
            "Pay special attention to:\n"
            "1. Revenue composition and concentration risk\n"
            "2. Fixed vs. variable cost structure\n"
            "3. Per-offering profitability (which products/services make money "
            "and which do not)\n"
            "4. Cash flow sustainability and runway\n"
            "5. Pricing alignment with value delivered and market rates\n"
            "6. Break-even thresholds at the company and offering level\n"
            "7. Key financial ratios relative to industry norms\n"
            "8. Overall financial health score with clear justification"
        )

        return "\n".join(parts)

    def parse_response(self, response_text: str, business_name: str) -> AgentReport:
        """Parse the structured LLM response into an AgentReport.

        The response is expected to contain `## SECTION_NAME` markers that
        delineate each section. This parser extracts sections, findings,
        recommendations, KPIs, action items, and follow-up questions.
        """
        report = AgentReport(
            agent_name=self.name,
            agent_display_name=self.display_name,
            business_name=business_name,
        )

        # ----- Split the response into sections by ## headings -----
        section_map = self._extract_sections(response_text)

        # ----- Populate the eight core report sections -----
        for key in self.SECTION_KEYS:
            report.sections[key] = section_map.get(key, "")

        # ----- Executive Summary -----
        report.executive_summary = section_map.get("Executive Summary", "")

        # ----- Key Findings -----
        findings_raw = section_map.get("Key Findings", "")
        report.findings = self._parse_findings(findings_raw)

        # ----- Recommendations -----
        recommendations_raw = section_map.get("Recommendations", "")
        report.recommendations = self._parse_recommendations(recommendations_raw)

        # ----- KPIs -----
        kpis_raw = section_map.get("KPIs", "")
        report.kpis = self._parse_kpis(kpis_raw)

        # ----- Action Items -----
        action_items_raw = section_map.get("Action Items", "")
        report.action_items = self._parse_action_items(action_items_raw)

        # ----- Follow-Up Questions -----
        follow_up_raw = section_map.get("Follow-Up Questions", "")
        report.follow_up_questions = self._parse_follow_up_questions(follow_up_raw)

        # ----- Metadata -----
        report.data_sources = ["business_profile", "financial_profile"]
        report.confidence_notes = (
            "Analysis confidence depends on the completeness and accuracy of "
            "the provided financial data. Sections marked with estimates or "
            "assumptions have lower confidence."
        )

        return report

    # ------------------------------------------------------------------
    # Section extraction
    # ------------------------------------------------------------------

    @staticmethod
    def _extract_sections(text: str) -> dict[str, str]:
        """Split Markdown text by level-2 headings into {heading: body}."""
        pattern = re.compile(r"^##\s+(.+)$", re.MULTILINE)
        matches = list(pattern.finditer(text))
        sections: dict[str, str] = {}
        for i, match in enumerate(matches):
            heading = match.group(1).strip()
            start = match.end()
            end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
            sections[heading] = text[start:end].strip()
        return sections

    # ------------------------------------------------------------------
    # Findings parser
    # ------------------------------------------------------------------

    @staticmethod
    def _parse_findings(raw: str) -> list[Finding]:
        """Parse `- [TYPE] Title: Description` lines."""
        findings: list[Finding] = []
        type_map = {
            "STRENGTH": FindingType.STRENGTH,
            "WEAKNESS": FindingType.WEAKNESS,
            "OPPORTUNITY": FindingType.OPPORTUNITY,
            "THREAT": FindingType.THREAT,
            "OBSERVATION": FindingType.OBSERVATION,
            "GAP": FindingType.GAP,
            "RISK": FindingType.RISK,
        }
        pattern = re.compile(
            r"^[-*]\s*\[(\w+)]\s*(.+?):\s*(.+)$", re.MULTILINE
        )
        for m in pattern.finditer(raw):
            ftype_str = m.group(1).upper()
            ftype = type_map.get(ftype_str, FindingType.OBSERVATION)
            findings.append(
                Finding(
                    finding_type=ftype,
                    title=m.group(2).strip(),
                    description=m.group(3).strip(),
                )
            )
        return findings

    # ------------------------------------------------------------------
    # Recommendations parser
    # ------------------------------------------------------------------

    @staticmethod
    def _parse_recommendations(raw: str) -> list[Recommendation]:
        """Parse numbered recommendations with sub-fields."""
        recommendations: list[Recommendation] = []

        # Split into individual recommendation blocks by numbered items
        blocks = re.split(r"\n(?=\d+\.\s)", raw.strip())

        priority_map = {
            "CRITICAL": Priority.CRITICAL,
            "HIGH": Priority.HIGH,
            "MEDIUM": Priority.MEDIUM,
            "LOW": Priority.LOW,
        }
        effort_map = {
            "QUICK_WIN": EffortLevel.QUICK_WIN,
            "SHORT_TERM": EffortLevel.SHORT_TERM,
            "MEDIUM_TERM": EffortLevel.MEDIUM_TERM,
            "LONG_TERM": EffortLevel.LONG_TERM,
        }

        for block in blocks:
            block = block.strip()
            if not block:
                continue

            # Extract title from the first line
            title_match = re.match(
                r"\d+\.\s*\*{0,2}(.+?)\*{0,2}\s*$", block, re.MULTILINE
            )
            title = title_match.group(1).strip() if title_match else "Untitled"
            # Strip any trailing bold markers
            title = re.sub(r"\*{1,2}$", "", title).strip()

            def _extract_field(label: str) -> str:
                pat = re.compile(
                    rf"\*{{0,2}}{label}\*{{0,2}}[:\s]+(.+?)(?=\n\*{{0,2}}\w|\n\d+\.\s|\Z)",
                    re.DOTALL | re.IGNORECASE,
                )
                m = pat.search(block)
                return m.group(1).strip() if m else ""

            priority_str = _extract_field("Priority").upper().replace(" ", "_")
            effort_str = _extract_field("Effort").upper().replace(" ", "_")
            description = _extract_field("Description")
            impact = _extract_field("Impact")

            # Action steps: collect bulleted sub-items after "Action Steps"
            action_steps: list[str] = []
            steps_match = re.search(
                r"\*{0,2}Action Steps\*{0,2}[:\s]*(.*?)(?=\n\*{0,2}\w|\n\d+\.\s|\Z)",
                block,
                re.DOTALL | re.IGNORECASE,
            )
            if steps_match:
                for line in steps_match.group(1).strip().splitlines():
                    step = re.sub(r"^\s*[-*]\s*", "", line).strip()
                    if step:
                        action_steps.append(step)

            # KPIs: collect bulleted sub-items after "KPIs"
            kpis: list[str] = []
            kpis_match = re.search(
                r"\*{0,2}KPIs\*{0,2}[:\s]*(.*?)(?=\n\*{0,2}\w|\n\d+\.\s|\Z)",
                block,
                re.DOTALL | re.IGNORECASE,
            )
            if kpis_match:
                for line in kpis_match.group(1).strip().splitlines():
                    kpi = re.sub(r"^\s*[-*]\s*", "", line).strip()
                    if kpi:
                        kpis.append(kpi)

            recommendations.append(
                Recommendation(
                    title=title,
                    description=description or block,
                    priority=priority_map.get(priority_str, Priority.MEDIUM),
                    effort=effort_map.get(effort_str, EffortLevel.MEDIUM_TERM),
                    estimated_impact=impact,
                    action_steps=action_steps,
                    kpis=kpis,
                )
            )

        return recommendations

    # ------------------------------------------------------------------
    # KPIs parser
    # ------------------------------------------------------------------

    @staticmethod
    def _parse_kpis(raw: str) -> list[KPI]:
        """Parse a Markdown table or bulleted list of KPIs."""
        kpis: list[KPI] = []

        # Try table format first: | KPI | Current | Target | Frequency |
        table_rows = re.findall(
            r"^\|(.+?)$", raw, re.MULTILINE
        )
        data_rows = [
            r for r in table_rows
            if not re.match(r"^\s*[-|:\s]+$", r)
        ]
        # Skip the header row if present
        for row in data_rows:
            cols = [c.strip() for c in row.split("|") if c.strip()]
            if len(cols) >= 1 and cols[0].lower() not in ("kpi", "metric", "name"):
                kpis.append(
                    KPI(
                        name=cols[0],
                        current_value=cols[1] if len(cols) > 1 else "",
                        target_value=cols[2] if len(cols) > 2 else "",
                        frequency=cols[3] if len(cols) > 3 else "",
                    )
                )

        # Fallback: bulleted list
        if not kpis:
            for line in raw.splitlines():
                line = line.strip()
                if line.startswith(("-", "*")):
                    text = re.sub(r"^[-*]\s*", "", line)
                    kpis.append(KPI(name=text))

        return kpis

    # ------------------------------------------------------------------
    # Action Items parser
    # ------------------------------------------------------------------

    @staticmethod
    def _parse_action_items(raw: str) -> list[ActionItem]:
        """Parse `- [PRIORITY] Action -- Deadline` lines."""
        items: list[ActionItem] = []
        priority_map = {
            "CRITICAL": Priority.CRITICAL,
            "HIGH": Priority.HIGH,
            "MEDIUM": Priority.MEDIUM,
            "LOW": Priority.LOW,
        }

        pattern = re.compile(
            r"^[-*]\s*\[(\w+)]\s*(.+?)(?:\s*[-\u2014]{1,2}\s*(.+))?$",
            re.MULTILINE,
        )
        for m in pattern.finditer(raw):
            priority_str = m.group(1).upper()
            items.append(
                ActionItem(
                    action=m.group(2).strip(),
                    priority=priority_map.get(priority_str, Priority.MEDIUM),
                    deadline=m.group(3).strip() if m.group(3) else "",
                )
            )
        return items

    # ------------------------------------------------------------------
    # Follow-up questions parser
    # ------------------------------------------------------------------

    @staticmethod
    def _parse_follow_up_questions(raw: str) -> list[str]:
        """Parse bulleted list of questions."""
        questions: list[str] = []
        for line in raw.splitlines():
            line = line.strip()
            if line.startswith(("-", "*")):
                q = re.sub(r"^[-*]\s*", "", line).strip()
                if q:
                    questions.append(q)
        return questions
