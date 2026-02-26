"""Product & Service Development Agent.

Analyzes the business's product and service portfolio, evaluates product-market
fit for each offering, classifies lifecycle stages, identifies adjacent
opportunities and sunset candidates, designs MVPs for new ideas, and recommends
packaging strategies to maximize revenue and customer value.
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


class ProductServiceDevelopmentAgent(BaseAgent):
    """Expert agent for product strategy, service design, and portfolio management."""

    name = "product_service_development"
    display_name = "Product & Service Development Agent"
    description = (
        "Evaluates the product and service portfolio for product-market fit, "
        "lifecycle positioning, adjacent opportunities, sunset candidates, "
        "MVP designs for new ideas, and packaging strategies."
    )
    requires_business_profile = True
    requires_financial_profile = True
    depends_on = ["business_overview", "financial_health"]

    # ------------------------------------------------------------------ #
    #  Section markers used in the LLM response for structured parsing    #
    # ------------------------------------------------------------------ #
    SECTION_MARKERS: list[str] = [
        "PORTFOLIO_ASSESSMENT",
        "PRODUCT_MARKET_FIT_SCORES",
        "LIFECYCLE_ANALYSIS",
        "ADJACENT_OPPORTUNITIES",
        "SUNSET_CANDIDATES",
        "MVP_DESIGNS",
        "PACKAGING_STRATEGY",
        "DEVELOPMENT_ROADMAP",
    ]

    SECTION_DISPLAY_NAMES: dict[str, str] = {
        "PORTFOLIO_ASSESSMENT": "Portfolio Assessment",
        "PRODUCT_MARKET_FIT_SCORES": "Product-Market Fit Scores",
        "LIFECYCLE_ANALYSIS": "Lifecycle Analysis",
        "ADJACENT_OPPORTUNITIES": "Adjacent Opportunities",
        "SUNSET_CANDIDATES": "Sunset Candidates",
        "MVP_DESIGNS": "MVP Designs",
        "PACKAGING_STRATEGY": "Packaging Strategy",
        "DEVELOPMENT_ROADMAP": "Development Roadmap",
    }

    # ------------------------------------------------------------------ #
    #  Prompts                                                            #
    # ------------------------------------------------------------------ #

    def get_system_prompt(self) -> str:
        """Return the system prompt defining this agent's expertise."""
        return """\
You are a senior Product & Service Development strategist with deep expertise in:

- **Product Strategy**: Portfolio management, product-market fit analysis,
  go-to-market planning, and competitive positioning of offerings.
- **Service Design**: Service blueprinting, experience mapping, capacity planning,
  and professionalisation of service delivery.
- **Portfolio Management**: Balancing investments across introduction, growth,
  maturity, and decline stage offerings to maximise long-term value.
- **Product-Market Fit**: Assessing demand signals, customer satisfaction,
  competitive intensity, and margin health for each offering independently.
- **Innovation & Adjacency**: Identifying logical extensions to the portfolio
  that leverage existing capabilities, customers, and channels.
- **Lifecycle Optimisation**: Knowing when to invest, harvest, or sunset an
  offering based on quantitative and qualitative signals.
- **MVP & Lean Methodology**: Designing minimum viable versions of new offerings
  that test core assumptions with minimal investment.
- **Packaging & Bundling**: Creating bundles, tiers, and packaging structures
  that increase average deal size, improve retention, and serve distinct segments.

You reason from first principles, back every assertion with evidence from the
provided business and financial context, and deliver actionable recommendations
with clear priorities, timelines, and KPIs. Your analysis is thorough yet
practical -- suitable for a small-to-mid-size business owner who needs to make
real decisions this quarter.

When data is incomplete, state your assumptions explicitly and flag what
additional data would sharpen the analysis."""

    def get_analysis_prompt(
        self,
        business_profile: BusinessProfile,
        financial_profile: Optional[FinancialProfile] = None,
        prior_reports: Optional[dict[str, AgentReport]] = None,
    ) -> str:
        """Build the analysis prompt with full business context."""
        context_parts: list[str] = []

        # Business context
        context_parts.append("BUSINESS CONTEXT:")
        context_parts.append(self.format_business_context(business_profile))

        # Financial context
        if financial_profile:
            context_parts.append("")
            context_parts.append(self.format_financial_context(financial_profile))

        # Prior reports
        if prior_reports:
            context_parts.append("")
            context_parts.append(self.format_prior_reports_context(prior_reports))

        full_context = "\n".join(context_parts)

        return f"""\
Perform a comprehensive Product & Service Development analysis for this business.
Use all the context below -- business profile, financial data, and any prior
agent findings -- to ground your analysis in real data.

---

{full_context}

---

Structure your response using the EXACT section markers below. Each section must
begin with `## SECTION_NAME` on its own line. Do NOT skip any section.

## PORTFOLIO_ASSESSMENT
Provide a holistic assessment of the current product/service portfolio:
- Overall portfolio health and balance (services vs products, revenue
  concentration across offerings).
- How well the portfolio serves existing customer segments.
- Portfolio gaps or redundancies.
- Strategic alignment of the portfolio with stated business goals.
- Key risks in the current portfolio composition.

## PRODUCT_MARKET_FIT_SCORES
For EACH offering in the portfolio, score the following dimensions on a
1-10 scale and provide brief justification:

1. **Demand Signal** (1-10): Evidence of market pull -- inbound inquiries,
   organic growth, repeat purchases, waitlists.
2. **Customer Satisfaction** (1-10): Retention, referrals, NPS indicators,
   complaint levels, expansion revenue.
3. **Competitive Position** (1-10): Differentiation, pricing power, barriers
   to entry, substitution risk.
4. **Margin Health** (1-10): Gross margin adequacy, pricing sustainability,
   cost-to-serve efficiency.

Calculate a **composite PMF score** (weighted average: Demand 30%, Satisfaction
30%, Competition 20%, Margin 20%) and classify each offering as:
- **Strong Fit** (7.5+)
- **Moderate Fit** (5.0 - 7.4)
- **Weak Fit** (below 5.0)

## LIFECYCLE_ANALYSIS
Classify each offering into one of four lifecycle stages and justify:
- **Introduction**: New to market, building awareness, investment phase.
- **Growth**: Accelerating adoption, scaling operations, market share gains.
- **Maturity**: Stable demand, optimisation focus, defending market share.
- **Decline**: Shrinking demand, margin erosion, increasing competitive pressure.

For each stage, recommend the appropriate strategic posture (invest, maintain,
harvest, or divest).

## ADJACENT_OPPORTUNITIES
Identify 3-5 adjacent offerings the business could add with *minimal* new
capability by leveraging:
- Existing skills and expertise.
- Current customer relationships and channels.
- Available infrastructure and tools.

For each opportunity, specify:
- What the offering would be.
- Which existing capability it leverages.
- Target customer segment.
- Estimated effort to launch (quick win / short-term / medium-term).
- Revenue potential (directional: low / medium / high).
- Risks or prerequisites.

## SUNSET_CANDIDATES
Identify any offerings that should be considered for sunsetting based on:
- Low or negative margin.
- Declining or minimal demand.
- High operational effort relative to return.
- Strategic misalignment with the business's direction.
- Cannibalisation of higher-value offerings.

For each candidate, provide:
- The specific offering and rationale.
- Estimated revenue at risk.
- Customer migration path (where to redirect those customers).
- Recommended sunset timeline and communication approach.
- If no offerings warrant sunsetting, state that clearly with reasoning.

## MVP_DESIGNS
For the top 2-3 adjacent opportunities (from the section above), design a
minimum viable version:
- **Core value hypothesis**: The single most important assumption to test.
- **MVP scope**: The smallest version that tests the hypothesis (features,
  deliverables, format).
- **Target early adopters**: Who to pilot with first.
- **Success criteria**: Quantitative thresholds that validate the hypothesis.
- **Estimated investment**: Time, money, and resources required.
- **Timeline**: From concept to first customer feedback.
- **Key risks and mitigations**.

## PACKAGING_STRATEGY
Recommend how the business should package and bundle its offerings:
- **Tiering**: Define 2-4 tiers (e.g., Starter / Professional / Enterprise)
  with clear feature and price differentiation.
- **Bundling**: Which offerings naturally bundle together for increased value?
- **Segment-based packaging**: Different packages for different customer segments.
- **Pricing architecture**: How the packaging supports pricing strategy
  (anchor pricing, decoy tiers, value metrics).
- **Migration paths**: How customers move up tiers over time.
- **Expected impact on average deal size and retention**.

## DEVELOPMENT_ROADMAP
Create a prioritised 12-month development roadmap that sequences:
- Quick wins (0-3 months).
- Medium-term initiatives (3-6 months).
- Longer-term bets (6-12 months).

For each item, include: description, priority (critical / high / medium / low),
estimated effort, expected impact, dependencies, and success KPIs.

---

After all sections, include:
- **Executive Summary**: A concise 3-5 sentence overview of the portfolio's
  state and the most important actions to take.
- **Key Findings**: List the most significant strengths, weaknesses,
  opportunities, and risks discovered.
- **Top 5 Recommendations**: Prioritised, actionable recommendations with
  rationale, effort level, and expected impact.
- **KPIs to Track**: 5-8 KPIs the business should monitor going forward.
- **Follow-Up Questions**: 3-5 questions that would sharpen this analysis
  if answered.

Be specific, evidence-based, and actionable. Avoid generic advice."""

    # ------------------------------------------------------------------ #
    #  Response parsing                                                   #
    # ------------------------------------------------------------------ #

    def parse_response(self, response_text: str, business_name: str) -> AgentReport:
        """Parse the structured LLM response into an AgentReport."""
        report = AgentReport(
            agent_name=self.name,
            agent_display_name=self.display_name,
            business_name=business_name,
        )

        # ---- Extract named sections ---------------------------------- #
        sections = self._extract_sections(response_text)
        for marker, content in sections.items():
            display = self.SECTION_DISPLAY_NAMES.get(marker, marker)
            report.sections[display] = content.strip()

        # ---- Executive Summary --------------------------------------- #
        exec_match = re.search(
            r"(?:##?\s*Executive\s+Summary)\s*\n(.*?)(?=\n##?\s|\Z)",
            response_text,
            re.DOTALL | re.IGNORECASE,
        )
        if exec_match:
            report.executive_summary = exec_match.group(1).strip()

        # ---- Findings ------------------------------------------------ #
        report.findings = self._extract_findings(response_text)

        # ---- Recommendations ----------------------------------------- #
        report.recommendations = self._extract_recommendations(response_text)

        # ---- KPIs ---------------------------------------------------- #
        report.kpis = self._extract_kpis(response_text)

        # ---- Action Items -------------------------------------------- #
        report.action_items = self._extract_action_items(response_text)

        # ---- Follow-Up Questions ------------------------------------- #
        report.follow_up_questions = self._extract_follow_up_questions(response_text)

        return report

    # ------------------------------------------------------------------ #
    #  Private helpers                                                    #
    # ------------------------------------------------------------------ #

    def _extract_sections(self, text: str) -> dict[str, str]:
        """Pull content between ## SECTION markers."""
        sections: dict[str, str] = {}
        for i, marker in enumerate(self.SECTION_MARKERS):
            pattern = rf"##\s*{marker}\s*\n(.*?)"
            # Lookahead: next marker or end-of-string
            if i < len(self.SECTION_MARKERS) - 1:
                next_markers = "|".join(self.SECTION_MARKERS[i + 1 :])
                pattern += rf"(?=\n##\s*(?:{next_markers}|Executive\s+Summary|Key\s+Findings|Top\s+\d|KPIs?\s+to|Follow[\-\s]Up))"
            else:
                pattern += r"(?=\n##?\s|$)"
            match = re.search(pattern, text, re.DOTALL | re.IGNORECASE)
            if match:
                sections[marker] = match.group(1)
        return sections

    def _extract_findings(self, text: str) -> list[Finding]:
        """Extract key findings from the response."""
        findings: list[Finding] = []
        findings_match = re.search(
            r"(?:##?\s*Key\s+Findings)\s*\n(.*?)(?=\n##?\s|\Z)",
            text,
            re.DOTALL | re.IGNORECASE,
        )
        if not findings_match:
            return findings

        findings_text = findings_match.group(1)
        type_map = {
            "strength": FindingType.STRENGTH,
            "weakness": FindingType.WEAKNESS,
            "opportunity": FindingType.OPPORTUNITY,
            "risk": FindingType.RISK,
            "threat": FindingType.THREAT,
            "gap": FindingType.GAP,
            "observation": FindingType.OBSERVATION,
        }

        for line in findings_text.strip().splitlines():
            line = line.strip().lstrip("-*> ")
            if not line:
                continue
            # Try to detect type from bracketed label e.g. [Strength]
            bracket_match = re.match(r"\[(\w+)\]\s*(.*)", line, re.IGNORECASE)
            if bracket_match:
                label = bracket_match.group(1).lower()
                body = bracket_match.group(2)
                finding_type = type_map.get(label, FindingType.OBSERVATION)
            else:
                body = line
                # Heuristic: classify based on keywords
                lower = line.lower()
                if any(w in lower for w in ("strength", "strong", "advantage")):
                    finding_type = FindingType.STRENGTH
                elif any(w in lower for w in ("weakness", "weak", "lack")):
                    finding_type = FindingType.WEAKNESS
                elif any(w in lower for w in ("opportunity", "potential", "could")):
                    finding_type = FindingType.OPPORTUNITY
                elif any(w in lower for w in ("risk", "threat", "danger", "vulnerable")):
                    finding_type = FindingType.RISK
                else:
                    finding_type = FindingType.OBSERVATION

            # Split on colon for title/description if present
            if ":" in body:
                title, description = body.split(":", 1)
                title = title.strip().strip("*")
                description = description.strip()
            else:
                title = body[:80].strip().strip("*")
                description = body.strip()

            findings.append(
                Finding(
                    finding_type=finding_type,
                    title=title,
                    description=description,
                )
            )
        return findings

    def _extract_recommendations(self, text: str) -> list[Recommendation]:
        """Extract the top recommendations from the response."""
        recommendations: list[Recommendation] = []
        rec_match = re.search(
            r"(?:##?\s*Top\s+\d+\s+Recommendations?)\s*\n(.*?)(?=\n##?\s|\Z)",
            text,
            re.DOTALL | re.IGNORECASE,
        )
        if not rec_match:
            return recommendations

        rec_text = rec_match.group(1)

        # Split on numbered items (1. / **1.** etc.)
        items = re.split(r"\n\s*(?:\*\*)?(\d+)\.\s*", rec_text)
        # items[0] is any preamble, then pairs of (number, content)
        for i in range(1, len(items) - 1, 2):
            content = items[i + 1].strip()
            if not content:
                continue

            # Title is typically the first line or bold text
            title_match = re.match(r"\*\*(.+?)\*\*[:\s]*(.*)", content, re.DOTALL)
            if title_match:
                title = title_match.group(1).strip()
                rest = title_match.group(2).strip()
            else:
                first_line, _, rest = content.partition("\n")
                title = first_line.strip().rstrip(":")
                rest = rest.strip()

            # Parse priority from text
            priority = Priority.MEDIUM
            priority_match = re.search(
                r"\b(critical|high|medium|low)\b", content, re.IGNORECASE
            )
            if priority_match:
                priority = Priority(priority_match.group(1).lower())

            # Parse effort from text
            effort = EffortLevel.MEDIUM_TERM
            effort_map = {
                "quick win": EffortLevel.QUICK_WIN,
                "short-term": EffortLevel.SHORT_TERM,
                "short term": EffortLevel.SHORT_TERM,
                "medium-term": EffortLevel.MEDIUM_TERM,
                "medium term": EffortLevel.MEDIUM_TERM,
                "long-term": EffortLevel.LONG_TERM,
                "long term": EffortLevel.LONG_TERM,
            }
            for label, level in effort_map.items():
                if label in content.lower():
                    effort = level
                    break

            # Extract action steps if listed
            action_steps: list[str] = []
            step_matches = re.findall(r"[-*]\s+(.+?)(?:\n|$)", rest)
            for step in step_matches:
                cleaned = step.strip()
                if cleaned and len(cleaned) > 10:
                    action_steps.append(cleaned)

            recommendations.append(
                Recommendation(
                    title=title,
                    description=rest[:500] if rest else title,
                    priority=priority,
                    effort=effort,
                    action_steps=action_steps[:6],
                )
            )

        return recommendations

    def _extract_kpis(self, text: str) -> list[KPI]:
        """Extract KPIs from the response."""
        kpis: list[KPI] = []
        kpi_match = re.search(
            r"(?:##?\s*KPIs?\s+to\s+Track)\s*\n(.*?)(?=\n##?\s|\Z)",
            text,
            re.DOTALL | re.IGNORECASE,
        )
        if not kpi_match:
            return kpis

        kpi_text = kpi_match.group(1)
        for line in kpi_text.strip().splitlines():
            line = line.strip().lstrip("-*0123456789.) ")
            if not line:
                continue
            # Try to split on colon or dash
            if ":" in line:
                name, desc = line.split(":", 1)
            elif " - " in line:
                name, desc = line.split(" - ", 1)
            else:
                name = line
                desc = ""

            name = name.strip().strip("*")
            desc = desc.strip()

            if name:
                kpis.append(
                    KPI(
                        name=name,
                        current_value="To be baselined",
                        target_value=desc if desc else "To be defined",
                        frequency="monthly",
                    )
                )
        return kpis

    def _extract_action_items(self, text: str) -> list[ActionItem]:
        """Derive action items from the Development Roadmap section."""
        action_items: list[ActionItem] = []
        roadmap_content = ""
        roadmap_match = re.search(
            r"##\s*DEVELOPMENT_ROADMAP\s*\n(.*?)(?=\n##?\s|\Z)",
            text,
            re.DOTALL | re.IGNORECASE,
        )
        if roadmap_match:
            roadmap_content = roadmap_match.group(1)

        if not roadmap_content:
            return action_items

        # Extract items that look like action items from the roadmap
        item_pattern = re.compile(
            r"[-*]\s+\*\*(.+?)\*\*[:\s]*(.*?)(?=\n[-*]\s+\*\*|\Z)",
            re.DOTALL,
        )
        for match in item_pattern.finditer(roadmap_content):
            title = match.group(1).strip()
            body = match.group(2).strip()

            # Detect priority
            priority = Priority.MEDIUM
            if re.search(r"\bcritical\b", body, re.IGNORECASE):
                priority = Priority.CRITICAL
            elif re.search(r"\bhigh\b", body, re.IGNORECASE):
                priority = Priority.HIGH
            elif re.search(r"\blow\b", body, re.IGNORECASE):
                priority = Priority.LOW

            # Detect timeline for deadline
            deadline = ""
            timeline_match = re.search(
                r"(\d+[-\s]?\d*\s*(?:weeks?|months?))", body, re.IGNORECASE
            )
            if timeline_match:
                deadline = timeline_match.group(1).strip()

            if title:
                action_items.append(
                    ActionItem(
                        action=title,
                        deadline=deadline or "See roadmap",
                        priority=priority,
                    )
                )

        return action_items

    def _extract_follow_up_questions(self, text: str) -> list[str]:
        """Extract follow-up questions from the response."""
        questions: list[str] = []
        q_match = re.search(
            r"(?:##?\s*Follow[\-\s]Up\s+Questions?)\s*\n(.*?)(?=\n##?\s|\Z)",
            text,
            re.DOTALL | re.IGNORECASE,
        )
        if not q_match:
            return questions

        for line in q_match.group(1).strip().splitlines():
            line = line.strip().lstrip("-*0123456789.) ")
            if line and line.endswith("?"):
                questions.append(line)
            elif line and len(line) > 15:
                questions.append(line)
        return questions
