from datetime import datetime
from enum import Enum as PyEnum
from typing import Optional

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Enum,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import relationship, Mapped, mapped_column

from .database import Base


class UserRole(str, PyEnum):
    ADMIN = "admin"
    CANDIDATE = "candidate"


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[UserRole] = mapped_column(Enum(UserRole), default=UserRole.ADMIN, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    candidate_profile: Mapped["Candidate"] = relationship("Candidate", back_populates="user", uselist=False)


class Candidate(Base):
    __tablename__ = "candidates"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    experience_level: Mapped[str] = mapped_column(String(100), nullable=False)
    applied_role: Mapped[str] = mapped_column(String(255), nullable=False)
    resume_path: Mapped[Optional[str]] = mapped_column(String(512), nullable=True)
    resume_encryption_iv: Mapped[Optional[str]] = mapped_column(String(64), nullable=True)
    extracted_skills: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    user: Mapped[User] = relationship("User", back_populates="candidate_profile")
    assessments: Mapped[list["Assessment"]] = relationship("Assessment", back_populates="candidate")


class QuestionType(str, PyEnum):
    TECHNICAL = "technical"
    APTITUDE = "aptitude"
    SPEAKING = "speaking"


class DifficultyLevel(str, PyEnum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


class Question(Base):
    __tablename__ = "questions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    type: Mapped[QuestionType] = mapped_column(Enum(QuestionType), index=True, nullable=False)
    difficulty: Mapped[DifficultyLevel] = mapped_column(
        Enum(DifficultyLevel), default=DifficultyLevel.MEDIUM, nullable=False
    )
    text: Mapped[str] = mapped_column(Text, nullable=False)
    category: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)  # e.g., DS, Algo, SQL, LR, Quant
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Assessment(Base):
    __tablename__ = "assessments"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    candidate_id: Mapped[int] = mapped_column(ForeignKey("candidates.id"), nullable=False)
    started_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    completed_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)

    technical_score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    aptitude_score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    speaking_score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    overall_score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    recommendation: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    strengths_summary: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    weaknesses_summary: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    candidate: Mapped[Candidate] = relationship("Candidate", back_populates="assessments")
    technical_responses: Mapped[list["TechnicalResponse"]] = relationship(
        "TechnicalResponse", back_populates="assessment", cascade="all, delete-orphan"
    )
    aptitude_responses: Mapped[list["AptitudeResponse"]] = relationship(
        "AptitudeResponse", back_populates="assessment", cascade="all, delete-orphan"
    )
    speaking_responses: Mapped[list["SpeakingResponse"]] = relationship(
        "SpeakingResponse", back_populates="assessment", cascade="all, delete-orphan"
    )
    proctoring_events: Mapped[list["ProctoringEvent"]] = relationship(
        "ProctoringEvent", back_populates="assessment", cascade="all, delete-orphan"
    )


class TechnicalResponse(Base):
    __tablename__ = "technical_responses"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    assessment_id: Mapped[int] = mapped_column(ForeignKey("assessments.id"), nullable=False)
    question_id: Mapped[int] = mapped_column(ForeignKey("questions.id"), nullable=False)
    answer_text: Mapped[str] = mapped_column(Text, nullable=False)
    score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    difficulty: Mapped[DifficultyLevel] = mapped_column(Enum(DifficultyLevel), nullable=False)
    weight: Mapped[float] = mapped_column(Float, default=1.0)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    assessment: Mapped[Assessment] = relationship("Assessment", back_populates="technical_responses")
    question: Mapped[Question] = relationship("Question")


class AptitudeResponse(Base):
    __tablename__ = "aptitude_responses"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    assessment_id: Mapped[int] = mapped_column(ForeignKey("assessments.id"), nullable=False)
    question_id: Mapped[int] = mapped_column(ForeignKey("questions.id"), nullable=False)
    answer_text: Mapped[str] = mapped_column(Text, nullable=False)
    score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    assessment: Mapped[Assessment] = relationship("Assessment", back_populates="aptitude_responses")
    question: Mapped[Question] = relationship("Question")


class SpeakingResponse(Base):
    __tablename__ = "speaking_responses"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    assessment_id: Mapped[int] = mapped_column(ForeignKey("assessments.id"), nullable=False)
    question_id: Mapped[int] = mapped_column(ForeignKey("questions.id"), nullable=False)
    audio_path: Mapped[str] = mapped_column(String(512), nullable=False)
    audio_encryption_iv: Mapped[Optional[str]] = mapped_column(String(64), nullable=True)
    transcript: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    assessment: Mapped[Assessment] = relationship("Assessment", back_populates="speaking_responses")
    question: Mapped[Question] = relationship("Question")


class ProctorEventType(str, PyEnum):
    TAB_SWITCH = "tab_switch"
    CAMERA_OFF = "camera_off"
    CAMERA_ON = "camera_on"
    WARNING_ACK = "warning_ack"


class ProctoringEvent(Base):
    __tablename__ = "proctoring_events"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    assessment_id: Mapped[int] = mapped_column(ForeignKey("assessments.id"), nullable=False)
    event_type: Mapped[ProctorEventType] = mapped_column(Enum(ProctorEventType), nullable=False)
    details: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    assessment: Mapped[Assessment] = relationship("Assessment", back_populates="proctoring_events")

