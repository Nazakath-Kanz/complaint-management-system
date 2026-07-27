from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app.routers import complaints, copilot

Base.metadata.create_all(bind=engine)

app = FastAPI(title="AIVOA Complaint Management System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(complaints.router, prefix="/api/complaints", tags=["complaints"])
app.include_router(copilot.router, prefix="/api/copilot", tags=["copilot"])


@app.get("/")
def health_check():
    return {"status": "AIVOA backend running"}