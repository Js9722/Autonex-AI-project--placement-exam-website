from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, EmailStr

from .models import DifficultyLevel, QuestionType, ProctorEventType, UserRole


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserBase(BaseModel):
    email: EmailStr


class UserCreate(UserBase):
    password: str
    role: UserRole = UserRole.ADMIN


class UserOut(UserBase):
    id: int
    role: UserRole
    created_at: datetime

    class Config:
        from_attributes = True


class CandidateRegisterRequest(BaseModel):
    name: str
    email: EmailStr
    experience_level: str
    applied_role: str


class CandidateOut(BaseModel):
    id: int
    name: str
    email: EmailStr
    experience_level: str
    applied_role: str
    extracted_skills: Optional[str] = None

    class Config:
        from_attributes = True


class QuestionOut(BaseModel):
    id: int
    type: QuestionType
    difficulty: DifficultyLevel
    text: str
    category: Optional[str] = None

    class Config:
        from_attributes = True


class AssessmentOverview(BaseModel):
    id: int
    candidate_id: int
    started_at: datetime
    completed_at: Optional[datetime] = None
    technical_score: Optional[float] = None
    aptitude_score: Optional[float] = None
    speaking_score: Optional[float] = None
    overall_score: Optional[float] = None
    recommendation: Optional[str] = None

    class Config:
        from_attributes = True


class TechnicalAnswerRequest(BaseModel):
    question_id: int
    answer_text: str


class AptitudeAnswerRequest(BaseModel):
    question_id: int
    answer_text: str


class SpeakingAnswerInit(BaseModel):
    question_id: int


class ProctorEventCreate(BaseModel):
    event_type: ProctorEventType
    details: Optional[str] = None


class AssessmentSummary(BaseModel):
    assessment: AssessmentOverview
    strengths_summary: Optional[str] = None
    weaknesses_summary: Optional[str] = None
    proctoring_events: List[ProctorEventCreate] = []


class CandidateWithAssessment(BaseModel):
    candidate: CandidateOut
    latest_assessment: Optional[AssessmentOverview] = None

