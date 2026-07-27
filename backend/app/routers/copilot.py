from fastapi import APIRouter, Depends, UploadFile, File
from sqlalchemy.orm import Session
from datetime import datetime
from app.database import get_db
from app.models import Complaint
from app.schemas import ChatRequest, ChatResponse, ComplaintOut
from app.agents.graph import complaint_graph
from app.services.document_parser import extract_text_from_file
import json

router = APIRouter()


def _run_graph_and_save(raw_input: str, complaint_id: int | None, db: Session) -> Complaint:
    existing_data = None
    complaint = None

    if complaint_id:
        complaint = db.query(Complaint).filter(Complaint.id == complaint_id).first()
        if complaint:
            existing_data = {
                col.name: str(value) if isinstance(value := getattr(complaint, col.name), datetime) else value
                for col in Complaint.__table__.columns
            }

    result = complaint_graph.invoke({
        "raw_input": raw_input,
        "existing_data": existing_data,
    })

    fields = result["extracted_fields"]
    ai_fields = {
        "risk_severity": result.get("risk_severity"),
        "recommended_action": result.get("recommended_action"),
        "root_cause_suggestion": result.get("root_cause_suggestion"),
        "capa_recommendation": result.get("capa_recommendation"),
        "is_duplicate": result.get("is_duplicate"),
        "duplicate_of_id": result.get("duplicate_of_id"),
        "ai_summary": result.get("ai_summary"),
        "completeness_score": result.get("completeness_score"),
        "missing_fields": json.dumps(result.get("missing_fields") or []),
    }

    if complaint:
        for key, value in {**fields, **ai_fields}.items():
            if hasattr(complaint, key) and value is not None:
                setattr(complaint, key, value)
    else:
        complaint = Complaint(**{
            k: v for k, v in {**fields, **ai_fields}.items()
            if hasattr(Complaint, k)
        })
        db.add(complaint)

    db.commit()
    db.refresh(complaint)
    complaint._reply_message = result["reply_message"]
    return complaint

def _build_complaint_out(complaint: Complaint) -> ComplaintOut:
    data = {col.name: getattr(complaint, col.name) for col in Complaint.__table__.columns}
    data["missing_fields"] = json.loads(data["missing_fields"]) if data.get("missing_fields") else []
    return ComplaintOut.model_validate(data)


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest, db: Session = Depends(get_db)):
    complaint = _run_graph_and_save(request.message, request.complaint_id, db)
    return ChatResponse(
        reply=complaint._reply_message,
        complaint=_build_complaint_out(complaint),
    )

@router.post("/upload", response_model=ChatResponse)
async def upload(
    file: UploadFile = File(...),
    complaint_id: int | None = None,
    db: Session = Depends(get_db),
):
    file_bytes = await file.read()
    raw_text = extract_text_from_file(file.filename, file_bytes)
    complaint = _run_graph_and_save(raw_text, complaint_id, db)
    return ChatResponse(
        reply=complaint._reply_message,
        complaint=_build_complaint_out(complaint),
    )