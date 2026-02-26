from __future__ import annotations
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from enum import Enum


class Priority(str, Enum):
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class EffortLevel(str, Enum):
    QUICK_WIN = "quick_win"  # < 1 week
    SHORT_TERM = "short_term"  # 1-4 weeks
    MEDIUM_TERM = "medium_term"  # 1-3 months
    LONG_TERM = "long_term"  # 3+ months


class FindingType(str, Enum):
    STRENGTH = "strength"
    WEAKNESS = "weakness"
    OPPORTUNITY = "opportunity"
    THREAT = "threat"
    OBSERVATION = "observation"
    GAP = "gap"
    RISK = "risk"


class Finding(BaseModel):
    finding_type: FindingType
    title: str
    description: str
    evidence: str = ""
    impact: str = ""
    related_offerings: list[str] = Field(default_factory=list)


class Recommendation(BaseModel):
    title: str
    description: str
    rationale: str = ""
    priority: Priority = Priority.MEDIUM
    effort: EffortLevel = EffortLevel.MEDIUM_TERM
    estimated_impact: str = ""
    estimated_cost: str = ""
    dependencies: list[str] = Field(default_factory=list)
    kpis: list[str] = Field(default_factory=list)
    action_steps: list[str] = Field(default_factory=list)
    owner: str = ""
    timeline: str = ""


class KPI(BaseModel):
    name: str
    current_value: str = ""
    target_value: str = ""
    measurement_method: str = ""
    frequency: str = ""  # daily, weekly, monthly, quarterly


class ActionItem(BaseModel):
    action: str
    owner: str = ""
    deadline: str = ""
    priority: Priority = Priority.MEDIUM
    status: str = "pending"
    dependencies: list[str] = Field(default_factory=list)


class AgentReport(BaseModel):
    agent_name: str
    agent_display_name: str
    business_name: str
    generated_at: datetime = Field(default_factory=datetime.now)
    executive_summary: str = ""

    findings: list[Finding] = Field(default_factory=list)
    recommendations: list[Recommendation] = Field(default_factory=list)
    kpis: list[KPI] = Field(default_factory=list)
    action_items: list[ActionItem] = Field(default_factory=list)

    # Raw analysis sections for the full report
    sections: dict[str, str] = Field(default_factory=dict)

    # Metadata
    data_sources: list[str] = Field(default_factory=list)
    confidence_notes: str = ""
    follow_up_questions: list[str] = Field(default_factory=list)

    def get_critical_findings(self) -> list[Finding]:
        return [f for f in self.findings if f.finding_type in (FindingType.RISK, FindingType.THREAT)]

    def get_quick_wins(self) -> list[Recommendation]:
        return [r for r in self.recommendations if r.effort == EffortLevel.QUICK_WIN]

    def get_high_priority_recommendations(self) -> list[Recommendation]:
        return [r for r in self.recommendations if r.priority in (Priority.CRITICAL, Priority.HIGH)]
