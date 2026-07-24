from __future__ import annotations

from datetime import date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, Index, Integer, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class CrimeCase(Base):
    __tablename__ = "crime_cases"
    __table_args__ = (
        Index("ix_crime_cases_district_crime_type", "district", "crime_type"),
        Index("ix_crime_cases_incident_date", "incident_date"),
        Index("ix_crime_cases_status", "status"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    fir_number: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    title: Mapped[str] = mapped_column(String(240))
    summary: Mapped[str] = mapped_column(Text)
    crime_type: Mapped[str] = mapped_column(String(120), index=True)
    status: Mapped[str] = mapped_column(String(60), index=True)
    district: Mapped[str] = mapped_column(String(120), index=True)
    police_station: Mapped[str] = mapped_column(String(160), index=True)
    investigating_officer: Mapped[str] = mapped_column(String(160))
    incident_date: Mapped[date] = mapped_column(Date, index=True)
    latitude: Mapped[float | None] = mapped_column(Numeric(9, 6), nullable=True)
    longitude: Mapped[float | None] = mapped_column(Numeric(9, 6), nullable=True)
    acts_sections: Mapped[str] = mapped_column(Text, default="")
    modus_operandi: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    entities: Mapped[list[CaseEntity]] = relationship(
        back_populates="case",
        cascade="all, delete-orphan",
        lazy="selectin",
    )


class CaseEntity(Base):
    __tablename__ = "case_entities"
    __table_args__ = (
        Index("ix_case_entities_entity_type_name", "entity_type", "name"),
        Index("ix_case_entities_identifier", "identifier"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    case_id: Mapped[int] = mapped_column(ForeignKey("crime_cases.id", ondelete="CASCADE"), index=True)
    entity_type: Mapped[str] = mapped_column(String(80), index=True)
    role: Mapped[str] = mapped_column(String(80), index=True)
    name: Mapped[str] = mapped_column(String(180), index=True)
    identifier: Mapped[str | None] = mapped_column(String(120), nullable=True, index=True)
    details: Mapped[str] = mapped_column(Text, default="")

    case: Mapped[CrimeCase] = relationship(back_populates="entities")

