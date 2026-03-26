from typing import Literal

from pydantic import BaseModel, Field


class EvidenceItem(BaseModel):
    source_id: str
    title: str
    url: str
    snippet: str
    source_type: str = "generic"
    reliability: float = Field(ge=0.0, le=1.0, default=0.5)


class BottleneckItem(BaseModel):
    stage: Literal["materials", "energy", "infrastructure"]
    constraint: str
    impact: str
    confidence: float = Field(ge=0.0, le=1.0, default=0.5)
    source_ids: list[str] = Field(default_factory=list)


class CriticOutput(BaseModel):
    contradictions: list[str] = Field(default_factory=list)
    unsupported_claims: list[str] = Field(default_factory=list)
    quality_score: float = Field(ge=0.0, le=1.0, default=0.5)


class RiskItem(BaseModel):
    stage: Literal["materials", "energy", "infrastructure", "cross_stage"] = "cross_stage"
    risk: str
    severity: Literal["low", "medium", "high", "critical"]
    likelihood: Literal["low", "medium", "high"]
    lead_time_impact_months: int = 0
    mitigation: str = ""
    source_ids: list[str] = Field(default_factory=list)


class ScopeResult(BaseModel):
    in_scope: bool
    reason: str


class AnalystState(BaseModel):
    question: str
    scope: ScopeResult | None = None
    evidence: list[EvidenceItem] = Field(default_factory=list)
    materials_findings: list[BottleneckItem] = Field(default_factory=list)
    energy_findings: list[BottleneckItem] = Field(default_factory=list)
    infrastructure_findings: list[BottleneckItem] = Field(default_factory=list)
    critic: CriticOutput | None = None
    scenario_risks: list[RiskItem] = Field(default_factory=list)
    final_report: str = ""
    error: str | None = None

