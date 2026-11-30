from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum

class RiskLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

class ArchitectureRule(BaseModel):
    rule_id: str
    description: str
    keywords_to_check: List[str]

class DocumentAnalysisResult(BaseModel):
    document_name: str
    extracted_text_length: int
    violations: List[str] = Field(default_factory=list)
    risk_level: RiskLevel = RiskLevel.LOW
    requires_human_approval: bool = True # تطبيق مبدأ Human-in-the-Loop من اليوم الأول
