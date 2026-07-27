from app.database import SessionLocal, Base, engine
from app.models import Complaint

Base.metadata.create_all(bind=engine)

seed_complaints = [
    {
        "complaint_source": "Distributor",
        "customer_name": "MedPlus Distributors",
        "product_name": "Amoxicillin Capsules",
        "product_strength": "500 mg",
        "batch_number": "AMX24501",
        "manufacturing_date": "2026-01-10",
        "expiry_date": "2028-01-10",
        "quantity_affected": "30 capsules",
        "complaint_type": "Discoloration",
        "complaint_date": "2026-06-12",
        "complaint_description": "Customer reported yellow discoloration on a portion of capsules in the batch.",
        "initial_severity": "Major",
        "priority": "Medium",
        "status": "Closed",
    },
    {
        "complaint_source": "Hospital",
        "customer_name": "St. Xavier's Hospital Pharmacy",
        "product_name": "Metformin Hydrochloride API",
        "product_strength": "IP/BP",
        "batch_number": "MFH260601A",
        "manufacturing_date": "2026-03-05",
        "expiry_date": "2028-03-05",
        "quantity_affected": "25 kg",
        "complaint_type": "Packaging Defect",
        "complaint_date": "2026-06-20",
        "complaint_description": "Torn HDPE drum liner reported on receipt, possible moisture exposure.",
        "initial_severity": "Critical",
        "priority": "High",
        "status": "Closed",
    },
    {
        "complaint_source": "Direct Customer",
        "customer_name": "Apollo Pharmacy",
        "product_name": "Paracetamol Tablets",
        "product_strength": "650 mg",
        "batch_number": "PCT24712",
        "manufacturing_date": "2026-02-18",
        "expiry_date": "2028-02-18",
        "quantity_affected": "100 tablets",
        "complaint_type": "Foreign Particle",
        "complaint_date": "2026-06-25",
        "complaint_description": "Customer found a small black particle embedded in one tablet.",
        "initial_severity": "Major",
        "priority": "High",
        "status": "Under Investigation",
    },
]


def run():
    db = SessionLocal()
    try:
        if db.query(Complaint).count() > 0:
            print("Complaints already exist, skipping seed.")
            return

        for data in seed_complaints:
            db.add(Complaint(**data))
        db.commit()
        print(f"Seeded {len(seed_complaints)} complaints.")
    finally:
        db.close()


if __name__ == "__main__":
    run()