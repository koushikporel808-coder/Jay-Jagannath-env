from pydantic import BaseModel, Field
from typing import Optional, List

class Observation(BaseModel):
    """What the AI agent sees"""
    property_status: str = Field(..., description="Is it occupied or vacant?")
    current_rent: float = Field(..., description="Current rent price")
    maintenance_requests: List[str] = Field(default=[], description="Pending repairs")

class Action(BaseModel):
    """What the AI agent can do"""
    command: str = Field(..., description="Action to take")
    value: Optional[float] = Field(None, description="New rent value")
    repair_id: Optional[int] = Field(None, description="Repair ID")