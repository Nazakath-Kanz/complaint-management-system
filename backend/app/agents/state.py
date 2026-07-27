from typing import TypedDict, Optional


class ComplaintState(TypedDict):
    raw_input: str
    existing_data: Optional[dict]

    extracted_fields: dict
    risk_severity: Optional[str]
    recommended_action: Optional[str]
    root_cause_suggestion: Optional[str]
    capa_recommendation: Optional[str]
    is_duplicate: Optional[str]
    duplicate_of_id: Optional[int]
    ai_summary: Optional[str]
    completeness_score: Optional[int]
    missing_fields: Optional[list]

    reply_message: str