import json
import re

from app.agents.llm import llm
from app.agents.state import ComplaintState
from app.agents.prompts import (
    EXTRACTION_PROMPT,
    RISK_ASSESSMENT_PROMPT,
    ROOT_CAUSE_PROMPT,
    CAPA_PROMPT,
    DUPLICATE_CHECK_PROMPT,
    COMPLETENESS_PROMPT,
    SUMMARY_PROMPT,
    REPLY_PROMPT,
)
from app.database import SessionLocal
from app.models import Complaint


def _parse_json(raw: str) -> dict:
    # Groq sometimes wraps JSON in markdown fences despite instructions, strip them
    cleaned = re.sub(r"```json|```", "", raw).strip()
    return json.loads(cleaned)


def extract_node(state: ComplaintState) -> dict:
    existing = state.get("existing_data") or {}
    prompt = EXTRACTION_PROMPT.format(
        existing_data=json.dumps(existing),
        raw_input=state["raw_input"],
    )
    response = llm.invoke(prompt)
    new_fields = _parse_json(response.content)

    # merge into existing data so state always carries the full picture,
    # not just what changed on this turn
    merged = {**existing, **{k: v for k, v in new_fields.items() if v is not None}}
    return {"extracted_fields": merged}


def risk_assessment_node(state: ComplaintState) -> dict:
    prompt = RISK_ASSESSMENT_PROMPT.format(
        complaint_data=json.dumps(state["extracted_fields"])
    )
    result = _parse_json(llm.invoke(prompt).content)
    return {
        "risk_severity": result.get("risk_severity"),
        "recommended_action": result.get("recommended_action"),
    }


def root_cause_node(state: ComplaintState) -> dict:
    prompt = ROOT_CAUSE_PROMPT.format(
        complaint_data=json.dumps(state["extracted_fields"])
    )
    result = _parse_json(llm.invoke(prompt).content)
    return {"root_cause_suggestion": result.get("root_cause_suggestion")}


def capa_node(state: ComplaintState) -> dict:
    prompt = CAPA_PROMPT.format(
        complaint_data=json.dumps(state["extracted_fields"])
    )
    result = _parse_json(llm.invoke(prompt).content)
    return {"capa_recommendation": result.get("capa_recommendation")}

def completeness_node(state: ComplaintState) -> dict:
    prompt = COMPLETENESS_PROMPT.format(
        complaint_data=json.dumps(state["extracted_fields"])
    )
    result = _parse_json(llm.invoke(prompt).content)
    return {
        "completeness_score": result.get("completeness_score"),
        "missing_fields": result.get("missing_fields"),
    }


def duplicate_check_node(state: ComplaintState) -> dict:
    db = SessionLocal()
    try:
        current_id = (state.get("existing_data") or {}).get("id")
        past = (
            db.query(Complaint)
            .filter(Complaint.id != current_id if current_id else True)
            .order_by(Complaint.id.desc())
            .limit(20)
            .all()
        )
        past_complaints = [
            {
                "id": c.id,
                "product_name": c.product_name,
                "batch_number": c.batch_number,
                "complaint_type": c.complaint_type,
            }
            for c in past
        ]
    finally:
        db.close()

    prompt = DUPLICATE_CHECK_PROMPT.format(
        complaint_data=json.dumps(state["extracted_fields"]),
        past_complaints=json.dumps(past_complaints),
    )
    result = _parse_json(llm.invoke(prompt).content)
    return {
        "is_duplicate": result.get("is_duplicate"),
        "duplicate_of_id": result.get("duplicate_of_id"),
    }


def summary_node(state: ComplaintState) -> dict:
    prompt = SUMMARY_PROMPT.format(
        complaint_data=json.dumps(state["extracted_fields"])
    )
    result = _parse_json(llm.invoke(prompt).content)
    return {"ai_summary": result.get("ai_summary")}


def reply_node(state: ComplaintState) -> dict:
    prompt = REPLY_PROMPT.format(
        extracted_fields=json.dumps(state["extracted_fields"]),
        complaint_data=json.dumps(state),
    )
    response = llm.invoke(prompt)
    return {"reply_message": response.content.strip()}