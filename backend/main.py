from fastapi import FastAPI, UploadFile, File, Form, Depends, HTTPException
from sqlalchemy.orm import Session
import shutil, os

from database import Base, engine, SessionLocal
from crud import *
from models import Candidate

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Mini Resume Management API")

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/upload")
def upload_resume(
    full_name: str = Form(...),
    dob: str = Form(...),
    contact_number: str = Form(...),
    address: str = Form(...),
    education: str = Form(...),
    graduation_year: int = Form(...),
    experience: int = Form(...),
    skills: str = Form(...),
    resume: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    file_path = f"{UPLOAD_DIR}/{resume.filename}"
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(resume.file, buffer)

    data = {
        "full_name": full_name,
        "dob": dob,
        "contact_number": contact_number,
        "address": address,
        "education": education,
        "graduation_year": graduation_year,
        "experience": experience,
        "skills": skills,
        "resume_path": file_path
    }

    return create_candidate(db, data)

@app.get("/candidates")
def list_candidates(skill: str = None, experience: int = None, graduation_year: int = None, db: Session = Depends(get_db)):
    return get_candidates(db, skill, experience, graduation_year)

@app.get("/candidates/{candidate_id}")
def get_candidate_api(candidate_id: int, db: Session = Depends(get_db)):
    candidate = get_candidate(db, candidate_id)
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")
    return candidate

@app.delete("/candidates/{candidate_id}")
def delete_candidate_api(candidate_id: int, db: Session = Depends(get_db)):
    candidate = delete_candidate(db, candidate_id)
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")
    return {"message": "Candidate deleted"}
