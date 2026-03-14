from pydantic import BaseModel
from typing import List
from schemas.areas import Area

class Observation(BaseModel):

    area: Area
    problem: str
    evidence: str


class ImageObservation(BaseModel):

    area: Area
    description: str
    thermal_anomaly: str
    
class RootCause(BaseModel):

    area: str
    problem: str
    root_cause: str


class SeverityAssessment(BaseModel):

    area: str
    problem: str
    severity: str
    reasoning: str


class DDRReport(BaseModel):

    property_issue_summary: str
    observations: List[str]
    root_causes: List[str]
    severity_assessment: List[str]
    recommended_actions: List[str]