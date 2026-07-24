from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class CaseEntityRead(BaseModel):
    id: int
    entity_type: str
    role: str
    name: str
    identifier: str | None = None
    details: str

    model_config = ConfigDict(from_attributes=True)


class CrimeCaseRead(BaseModel):
    id: int
    fir_number: str
    title: str
    summary: str
    crime_type: str
    status: str
    district: str
    police_station: str
    investigating_officer: str
    incident_date: date
    latitude: float | None = None
    longitude: float | None = None
    acts_sections: str
    modus_operandi: str
    entities: list[CaseEntityRead] = Field(default_factory=list)

    model_config = ConfigDict(from_attributes=True)


class CrimeCaseListItem(BaseModel):
    id: int
    fir_number: str
    title: str
    crime_type: str
    status: str
    district: str
    police_station: str
    investigating_officer: str
    incident_date: date
    summary: str

    model_config = ConfigDict(from_attributes=True)


class CaseSearchFilters(BaseModel):
    query: str | None = None
    district: str | None = None
    police_station: str | None = None
    crime_type: str | None = None
    status: str | None = None
    start_date: date | None = None
    end_date: date | None = None
    page: int = Field(default=1, ge=1)
    page_size: int = Field(default=20, ge=1, le=100)

