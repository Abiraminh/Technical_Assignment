from sqlalchemy.orm import Session
from models import Candidate

def create_candidate(db: Session, data: dict):
    candidate = Candidate(**data)
    db.add(candidate)
    db.commit()
    db.refresh(candidate)
    return candidate

def get_candidates(db: Session, skill=None, exp=None, grad_year=None):
    query = db.query(Candidate)
    if skill:
        query = query.filter(Candidate.skills.contains(skill))
    if exp:
        query = query.filter(Candidate.experience == exp)
    if grad_year:
        query = query.filter(Candidate.graduation_year == grad_year)
    return query.all()

def get_candidate(db: Session, candidate_id: int):
    return db.query(Candidate).filter(Candidate.id == candidate_id).first()

def delete_candidate(db: Session, candidate_id: int):
    candidate = get_candidate(db, candidate_id)
    if candidate:
        db.delete(candidate)
        db.commit()
    return candidate
