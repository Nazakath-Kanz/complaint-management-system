from pydantic import BaseModel
from datetime import datetime


class ComplaintOut(BaseModel):
    id: int
    complaint_source: str | None = None
    customer_name: str | None = None
    product_name: str | None = None
    product_strength: str | None = None
    batch_number: str | None = None
    manufacturing_date: str | None = None
    expiry_date: str | None = None
    quantity_affected: str | None = None
    complaint_type: str | None = None
    complaint_date: str | None = None
    complaint_description: str | None = None
    initial_severity: str | None = None
    priority: str | None = None
    risk_severity: str | None = None
    recommended_action: str | None = None
    root_cause_suggestion: str | None = None
    capa_recommendation: str | None = None
    is_duplicate: str | None = None
    duplicate_of_id: int | None = None
    ai_summary: str | None = None
    completeness_score: int | None = None
    missing_fields: list[str] | None = None
    status: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ChatRequest(BaseModel):
    message: str
    complaint_id: int | None = None


class ChatResponse(BaseModel):
    reply: str
    complaint: ComplaintOut