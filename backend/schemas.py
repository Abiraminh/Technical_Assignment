from pydantic import BaseModel

class CandidateBase(BaseModel):
    full_name: str
    dob: str
    contact_number: str
    address: str
    education: str
    graduation_year: int
    experience: int
    skills: str

class CandidateResponse(CandidateBase):
    id: int
    resume_path: str

    class Config:
        orm_mode = True
