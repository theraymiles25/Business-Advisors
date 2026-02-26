from __future__ import annotations
from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum


class OfferingType(str, Enum):
    SERVICE = "service"
    PRODUCT = "product"
    HYBRID = "hybrid"


class LifecycleStage(str, Enum):
    INTRODUCTION = "introduction"
    GROWTH = "growth"
    MATURITY = "maturity"
    DECLINE = "decline"


class Offering(BaseModel):
    name: str
    offering_type: OfferingType
    description: str
    target_customer: str = ""
    delivery_method: str = ""
    pricing: str = ""
    lifecycle_stage: Optional[LifecycleStage] = None
    revenue_contribution_pct: Optional[float] = None
    notes: str = ""


class Stakeholder(BaseModel):
    name: str
    role: str
    responsibilities: str = ""
    is_key_person: bool = False
    notes: str = ""


class CustomerSegment(BaseModel):
    name: str
    description: str
    estimated_pct_of_revenue: Optional[float] = None
    size_estimate: str = ""
    notes: str = ""


class Competitor(BaseModel):
    name: str
    description: str = ""
    strengths: list[str] = Field(default_factory=list)
    weaknesses: list[str] = Field(default_factory=list)
    estimated_market_share: str = ""
    pricing_comparison: str = ""


class SWOTAnalysis(BaseModel):
    strengths: list[str] = Field(default_factory=list)
    weaknesses: list[str] = Field(default_factory=list)
    opportunities: list[str] = Field(default_factory=list)
    threats: list[str] = Field(default_factory=list)


class BusinessProfile(BaseModel):
    business_name: str
    industry: str
    sub_industry: str = ""
    naics_code: str = ""
    business_type: str = ""  # LLC, Corp, Sole Prop, etc.
    years_in_operation: Optional[int] = None
    location: str = ""
    website: str = ""
    mission_statement: str = ""
    vision_statement: str = ""
    value_proposition: str = ""

    # What the business offers
    offerings: list[Offering] = Field(default_factory=list)

    # People
    team_size: Optional[int] = None
    stakeholders: list[Stakeholder] = Field(default_factory=list)

    # Customers
    customer_segments: list[CustomerSegment] = Field(default_factory=list)
    ideal_customer_profile: str = ""
    total_active_customers: Optional[int] = None

    # Market
    target_market: str = ""
    geographic_reach: str = ""
    competitors: list[Competitor] = Field(default_factory=list)

    # Operations
    tools_and_software: list[str] = Field(default_factory=list)
    key_processes: list[str] = Field(default_factory=list)
    vendors_and_partners: list[str] = Field(default_factory=list)

    # SWOT
    swot: Optional[SWOTAnalysis] = None

    # Business Model Canvas
    key_partners: list[str] = Field(default_factory=list)
    key_activities: list[str] = Field(default_factory=list)
    key_resources: list[str] = Field(default_factory=list)
    customer_relationships: list[str] = Field(default_factory=list)
    channels: list[str] = Field(default_factory=list)
    cost_structure_summary: str = ""
    revenue_streams_summary: str = ""

    # Additional context
    current_challenges: list[str] = Field(default_factory=list)
    goals_short_term: list[str] = Field(default_factory=list)
    goals_long_term: list[str] = Field(default_factory=list)
    additional_notes: str = ""

    def get_services(self) -> list[Offering]:
        return [o for o in self.offerings if o.offering_type == OfferingType.SERVICE]

    def get_products(self) -> list[Offering]:
        return [o for o in self.offerings if o.offering_type == OfferingType.PRODUCT]

    def get_key_people(self) -> list[Stakeholder]:
        return [s for s in self.stakeholders if s.is_key_person]
