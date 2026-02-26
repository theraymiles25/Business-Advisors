"""Shared skills for the Business Advisors suite.

Each skill provides focused business analysis capabilities that agents
invoke via BaseAgent.call_skill(). Skills are stateless and can be
instantiated as needed.

Usage:
    from shared.skills import FinancialCalculatorSkill, SWOTBuilderSkill

    calc = FinancialCalculatorSkill()
    result = calc.calculate_gross_margin(revenue=500_000, cogs=200_000)

    swot = SWOTBuilderSkill()
    prompt = swot.get_prompt(profile)
"""

from shared.skills.business_intake import BusinessIntakeSkill
from shared.skills.web_research import WebResearchSkill
from shared.skills.financial_calculator import (
    FinancialCalculatorSkill,
    CalculationResult,
    ProjectionRow,
    UnitEconomics,
)
from shared.skills.report_generator import ReportGeneratorSkill
from shared.skills.swot_builder import SWOTBuilderSkill
from shared.skills.diagram_builder import (
    DiagramBuilderSkill,
    FlowNode,
    FlowEdge,
    OrgNode,
)
from shared.skills.benchmark_lookup import BenchmarkLookupSkill
from shared.skills.github_publish import GitHubPublishSkill, GitHubPublishError
from shared.skills.data_visualizer import (
    DataVisualizerSkill,
    ChartData,
    MultiSeriesData,
)
from shared.skills.recommendation_prioritizer import (
    RecommendationPrioritizerSkill,
    ICEScore,
    WeightedScore,
    PrioritizedRoadmap,
)
from shared.skills.action_plan_builder import (
    ActionPlanBuilderSkill,
    ActionPlan,
    ActionPhase,
    DetailedActionItem,
    Milestone,
)
from shared.skills.kpi_definer import KPIDefinerSkill, KPIDefinition
from shared.skills.follow_up_questionnaire import FollowUpQuestionnaireSkill
from shared.skills.financial_context_reader import (
    FinancialContextReaderSkill,
    ExtractedMetric,
    FinancialContextSummary,
)

__all__ = [
    # Skills
    "BusinessIntakeSkill",
    "WebResearchSkill",
    "FinancialCalculatorSkill",
    "ReportGeneratorSkill",
    "SWOTBuilderSkill",
    "DiagramBuilderSkill",
    "BenchmarkLookupSkill",
    "GitHubPublishSkill",
    "DataVisualizerSkill",
    "RecommendationPrioritizerSkill",
    "ActionPlanBuilderSkill",
    "KPIDefinerSkill",
    "FollowUpQuestionnaireSkill",
    "FinancialContextReaderSkill",
    # Data classes
    "CalculationResult",
    "ProjectionRow",
    "UnitEconomics",
    "FlowNode",
    "FlowEdge",
    "OrgNode",
    "ChartData",
    "MultiSeriesData",
    "ICEScore",
    "WeightedScore",
    "PrioritizedRoadmap",
    "ActionPlan",
    "ActionPhase",
    "DetailedActionItem",
    "Milestone",
    "KPIDefinition",
    "ExtractedMetric",
    "FinancialContextSummary",
    # Exceptions
    "GitHubPublishError",
]
