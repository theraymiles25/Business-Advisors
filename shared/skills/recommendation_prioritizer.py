"""Recommendation Prioritizer Skill - Scores recommendations using ICE framework.

Implements Impact x Confidence x Ease (ICE) scoring for prioritizing
business recommendations. Also supports weighted scoring with custom
criteria and generates prioritized action roadmaps.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

from models.agent_report import AgentReport, Recommendation, Priority, EffortLevel


@dataclass
class ICEScore:
    """ICE scoring result for a single recommendation."""

    recommendation_title: str
    impact: float  # 1-10
    confidence: float  # 1-10
    ease: float  # 1-10
    ice_score: float  # impact * confidence * ease
    rank: int = 0
    notes: str = ""

    @property
    def category(self) -> str:
        """Classify the score into a priority category."""
        if self.ice_score >= 500:
            return "immediate"
        if self.ice_score >= 300:
            return "high"
        if self.ice_score >= 150:
            return "medium"
        return "low"


@dataclass
class WeightedScore:
    """Custom weighted scoring result."""

    recommendation_title: str
    criteria_scores: dict[str, float]  # criterion_name -> score
    criteria_weights: dict[str, float]  # criterion_name -> weight
    total_score: float
    rank: int = 0


@dataclass
class PrioritizedRoadmap:
    """A prioritized implementation roadmap."""

    immediate: list[ICEScore] = field(default_factory=list)  # Do now (weeks 1-2)
    short_term: list[ICEScore] = field(default_factory=list)  # Next 1-3 months
    medium_term: list[ICEScore] = field(default_factory=list)  # 3-6 months
    deferred: list[ICEScore] = field(default_factory=list)  # 6+ months or low priority


class RecommendationPrioritizerSkill:
    """Scores and prioritizes business recommendations using ICE and custom frameworks.

    ICE scoring evaluates each recommendation on three dimensions:
    - Impact (1-10): How much will this move the needle?
    - Confidence (1-10): How sure are we this will work?
    - Ease (1-10): How easy is it to implement?

    The ICE score = Impact x Confidence x Ease (max 1000).
    """

    # ------------------------------------------------------------------
    # Prompt generation
    # ------------------------------------------------------------------

    def get_prompt(self, recommendations: list[Recommendation]) -> str:
        """Return a prompt for the LLM to score recommendations using ICE.

        Args:
            recommendations: List of recommendations to score.

        Returns:
            A structured scoring prompt.
        """
        rec_text = self._format_recommendations(recommendations)

        return (
            "You are a strategic prioritization expert. Score each recommendation "
            "using the ICE framework (Impact x Confidence x Ease).\n\n"
            "SCORING CRITERIA:\n"
            "- Impact (1-10): How significantly will this affect key business metrics?\n"
            "  10 = Transformative impact on revenue/growth\n"
            "  7-9 = Major measurable improvement\n"
            "  4-6 = Moderate improvement\n"
            "  1-3 = Minor or incremental improvement\n\n"
            "- Confidence (1-10): How certain are we this will succeed?\n"
            "  10 = Proven approach with strong evidence\n"
            "  7-9 = High confidence based on data/experience\n"
            "  4-6 = Reasonable confidence with some uncertainty\n"
            "  1-3 = Experimental or high uncertainty\n\n"
            "- Ease (1-10): How easy is this to implement?\n"
            "  10 = Can do immediately with existing resources\n"
            "  7-9 = Straightforward with minor effort\n"
            "  4-6 = Moderate effort and resources needed\n"
            "  1-3 = Complex, expensive, or time-consuming\n\n"
            "RECOMMENDATIONS TO SCORE:\n\n"
            f"{rec_text}\n\n"
            "For each recommendation, provide:\n"
            "- Impact score and justification\n"
            "- Confidence score and justification\n"
            "- Ease score and justification\n"
            "- ICE Score (Impact x Confidence x Ease)\n"
            "- Priority ranking (1 = highest priority)\n"
            "- Implementation notes\n\n"
            "Then provide a prioritized implementation roadmap:\n"
            "- Immediate (weeks 1-2): Quick wins with high ICE scores\n"
            "- Short-Term (1-3 months): High-impact items\n"
            "- Medium-Term (3-6 months): Important but complex items\n"
            "- Deferred: Lower priority or dependent items"
        )

    def format_context(
        self, scores: list[ICEScore], roadmap: Optional[PrioritizedRoadmap] = None
    ) -> str:
        """Format scoring results as a context block.

        Args:
            scores: List of ICE scores.
            roadmap: Optional prioritized roadmap.

        Returns:
            A formatted context string.
        """
        lines = ["PRIORITIZED RECOMMENDATIONS (by ICE score):"]
        sorted_scores = sorted(scores, key=lambda s: s.ice_score, reverse=True)
        for i, s in enumerate(sorted_scores, 1):
            lines.append(
                f"  {i}. {s.recommendation_title} "
                f"(ICE: {s.ice_score:.0f} | I:{s.impact} C:{s.confidence} E:{s.ease}) "
                f"[{s.category}]"
            )

        if roadmap:
            lines.append("\nIMPLEMENTATION ROADMAP:")
            if roadmap.immediate:
                lines.append("  Immediate:")
                for s in roadmap.immediate:
                    lines.append(f"    - {s.recommendation_title}")
            if roadmap.short_term:
                lines.append("  Short-Term:")
                for s in roadmap.short_term:
                    lines.append(f"    - {s.recommendation_title}")
            if roadmap.medium_term:
                lines.append("  Medium-Term:")
                for s in roadmap.medium_term:
                    lines.append(f"    - {s.recommendation_title}")
            if roadmap.deferred:
                lines.append("  Deferred:")
                for s in roadmap.deferred:
                    lines.append(f"    - {s.recommendation_title}")

        return "\n".join(lines)

    # ------------------------------------------------------------------
    # ICE scoring
    # ------------------------------------------------------------------

    def score_ice(
        self,
        recommendation: Recommendation,
        impact: float,
        confidence: float,
        ease: float,
        notes: str = "",
    ) -> ICEScore:
        """Score a single recommendation using ICE.

        Args:
            recommendation: The recommendation to score.
            impact: Impact score (1-10).
            confidence: Confidence score (1-10).
            ease: Ease of implementation score (1-10).
            notes: Optional scoring notes.

        Returns:
            ICEScore with computed score.

        Raises:
            ValueError: If any score is outside the 1-10 range.
        """
        for name, value in [("impact", impact), ("confidence", confidence), ("ease", ease)]:
            if not 1 <= value <= 10:
                raise ValueError(f"{name} must be between 1 and 10, got {value}")

        return ICEScore(
            recommendation_title=recommendation.title,
            impact=impact,
            confidence=confidence,
            ease=ease,
            ice_score=impact * confidence * ease,
            notes=notes,
        )

    def auto_score_from_attributes(
        self, recommendation: Recommendation
    ) -> ICEScore:
        """Auto-generate ICE scores from a Recommendation's priority and effort fields.

        This is a heuristic-based scoring used when manual scores are unavailable.

        Args:
            recommendation: The recommendation with priority and effort set.

        Returns:
            ICEScore with estimated scores.
        """
        # Map priority to estimated impact
        impact_map = {
            Priority.CRITICAL: 9.0,
            Priority.HIGH: 7.5,
            Priority.MEDIUM: 5.5,
            Priority.LOW: 3.0,
        }

        # Map effort to estimated ease (inverse relationship)
        ease_map = {
            EffortLevel.QUICK_WIN: 9.0,
            EffortLevel.SHORT_TERM: 7.0,
            EffortLevel.MEDIUM_TERM: 5.0,
            EffortLevel.LONG_TERM: 3.0,
        }

        impact = impact_map.get(recommendation.priority, 5.0)
        ease = ease_map.get(recommendation.effort, 5.0)
        confidence = 6.0  # default moderate confidence

        return ICEScore(
            recommendation_title=recommendation.title,
            impact=impact,
            confidence=confidence,
            ease=ease,
            ice_score=impact * confidence * ease,
            notes="Auto-scored from priority and effort attributes",
        )

    def score_all(
        self, recommendations: list[Recommendation]
    ) -> list[ICEScore]:
        """Auto-score and rank all recommendations.

        Args:
            recommendations: List of recommendations to score.

        Returns:
            Sorted list of ICEScore objects (highest score first).
        """
        scores = [self.auto_score_from_attributes(r) for r in recommendations]
        scores.sort(key=lambda s: s.ice_score, reverse=True)
        for i, s in enumerate(scores, 1):
            s.rank = i
        return scores

    def score_all_manual(
        self,
        score_data: list[dict],
        recommendations: list[Recommendation],
    ) -> list[ICEScore]:
        """Score recommendations with manually provided ICE values.

        Args:
            score_data: List of dicts with keys 'title', 'impact', 'confidence', 'ease'.
            recommendations: Matching list of Recommendation objects.

        Returns:
            Sorted list of ICEScore objects.
        """
        rec_map = {r.title: r for r in recommendations}
        scores: list[ICEScore] = []

        for entry in score_data:
            title = entry["title"]
            rec = rec_map.get(title)
            if rec is None:
                continue
            score = self.score_ice(
                rec,
                impact=float(entry["impact"]),
                confidence=float(entry["confidence"]),
                ease=float(entry["ease"]),
                notes=entry.get("notes", ""),
            )
            scores.append(score)

        scores.sort(key=lambda s: s.ice_score, reverse=True)
        for i, s in enumerate(scores, 1):
            s.rank = i
        return scores

    # ------------------------------------------------------------------
    # Weighted scoring
    # ------------------------------------------------------------------

    def score_weighted(
        self,
        recommendation: Recommendation,
        criteria_scores: dict[str, float],
        criteria_weights: dict[str, float],
    ) -> WeightedScore:
        """Score a recommendation using custom weighted criteria.

        Args:
            recommendation: The recommendation to score.
            criteria_scores: Dict of criterion_name -> score (1-10).
            criteria_weights: Dict of criterion_name -> weight (should sum to 1.0).

        Returns:
            WeightedScore with computed total.
        """
        total = sum(
            criteria_scores.get(c, 0) * criteria_weights.get(c, 0)
            for c in criteria_weights
        )
        return WeightedScore(
            recommendation_title=recommendation.title,
            criteria_scores=criteria_scores,
            criteria_weights=criteria_weights,
            total_score=round(total, 2),
        )

    # ------------------------------------------------------------------
    # Roadmap generation
    # ------------------------------------------------------------------

    def generate_roadmap(self, scores: list[ICEScore]) -> PrioritizedRoadmap:
        """Generate a prioritized implementation roadmap from ICE scores.

        Args:
            scores: List of ICE scores (sorted or unsorted).

        Returns:
            PrioritizedRoadmap with recommendations assigned to timeframes.
        """
        roadmap = PrioritizedRoadmap()
        sorted_scores = sorted(scores, key=lambda s: s.ice_score, reverse=True)

        for s in sorted_scores:
            if s.category == "immediate":
                roadmap.immediate.append(s)
            elif s.category == "high":
                roadmap.short_term.append(s)
            elif s.category == "medium":
                roadmap.medium_term.append(s)
            else:
                roadmap.deferred.append(s)

        return roadmap

    def generate_roadmap_from_reports(
        self, reports: list[AgentReport]
    ) -> tuple[list[ICEScore], PrioritizedRoadmap]:
        """Score all recommendations from multiple reports and generate a roadmap.

        Args:
            reports: List of agent reports.

        Returns:
            Tuple of (all scores, prioritized roadmap).
        """
        all_recs: list[Recommendation] = []
        for report in reports:
            all_recs.extend(report.recommendations)

        scores = self.score_all(all_recs)
        roadmap = self.generate_roadmap(scores)
        return scores, roadmap

    # ------------------------------------------------------------------
    # Markdown output
    # ------------------------------------------------------------------

    def format_scores_markdown(self, scores: list[ICEScore]) -> str:
        """Render ICE scores as a Markdown table.

        Args:
            scores: List of ICE scores (should be sorted).

        Returns:
            Markdown table string.
        """
        lines = [
            "| Rank | Recommendation | Impact | Confidence | Ease | ICE Score | Category |",
            "|------|---------------|--------|------------|------|-----------|----------|",
        ]
        for s in scores:
            lines.append(
                f"| {s.rank} | {s.recommendation_title} | {s.impact:.0f} | "
                f"{s.confidence:.0f} | {s.ease:.0f} | {s.ice_score:.0f} | {s.category} |"
            )
        return "\n".join(lines)

    def format_roadmap_markdown(self, roadmap: PrioritizedRoadmap) -> str:
        """Render a roadmap as Markdown.

        Args:
            roadmap: The prioritized roadmap.

        Returns:
            Markdown string.
        """
        lines = ["## Implementation Roadmap\n"]

        phases = [
            ("Immediate (Weeks 1-2)", roadmap.immediate),
            ("Short-Term (1-3 Months)", roadmap.short_term),
            ("Medium-Term (3-6 Months)", roadmap.medium_term),
            ("Deferred (6+ Months)", roadmap.deferred),
        ]

        for title, items in phases:
            lines.append(f"### {title}\n")
            if items:
                for s in items:
                    lines.append(
                        f"- **{s.recommendation_title}** (ICE: {s.ice_score:.0f})"
                    )
                    if s.notes:
                        lines.append(f"  *{s.notes}*")
            else:
                lines.append("- *(none)*")
            lines.append("")

        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _format_recommendations(self, recommendations: list[Recommendation]) -> str:
        """Format recommendations for inclusion in a prompt."""
        lines: list[str] = []
        for i, rec in enumerate(recommendations, 1):
            lines.append(f"{i}. {rec.title}")
            lines.append(f"   Description: {rec.description}")
            lines.append(f"   Current Priority: {rec.priority.value}")
            lines.append(f"   Current Effort Estimate: {rec.effort.value}")
            if rec.estimated_impact:
                lines.append(f"   Estimated Impact: {rec.estimated_impact}")
            if rec.estimated_cost:
                lines.append(f"   Estimated Cost: {rec.estimated_cost}")
            if rec.dependencies:
                lines.append(f"   Dependencies: {', '.join(rec.dependencies)}")
            lines.append("")
        return "\n".join(lines)
