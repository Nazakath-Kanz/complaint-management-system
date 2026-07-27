from sqlalchemy import Column, Integer, String, Text, DateTime, func

from app.database import Base


class Complaint(Base):
    __tablename__ = "complaints"

    id = Column(Integer, primary_key=True, index=True)

    # Origin & customer details
    complaint_source = Column(String, nullable=True)
    customer_name = Column(String, nullable=True)

    # Product & batch identification
    product_name = Column(String, nullable=True)
    product_strength = Column(String, nullable=True)
    batch_number = Column(String, nullable=True)
    manufacturing_date = Column(String, nullable=True)
    expiry_date = Column(String, nullable=True)
    quantity_affected = Column(String, nullable=True)

    # Complaint details
    complaint_type = Column(String, nullable=True)
    complaint_date = Column(String, nullable=True)
    complaint_description = Column(Text, nullable=True)

    # Initial assessment
    initial_severity = Column(String, nullable=True)
    priority = Column(String, nullable=True)

    # AI Co-pilot risk assessment (bonus features live here)
    risk_severity = Column(String, nullable=True)
    recommended_action = Column(Text, nullable=True)
    root_cause_suggestion = Column(Text, nullable=True)
    capa_recommendation = Column(Text, nullable=True)
    is_duplicate = Column(String, nullable=True)
    duplicate_of_id = Column(Integer, nullable=True)
    ai_summary = Column(Text, nullable=True)
    completeness_score = Column(Integer, nullable=True)
    missing_fields = Column(Text, nullable=True)

    status = Column(String, default="Pending Triage")
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())