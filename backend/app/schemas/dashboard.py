from datetime import date

from pydantic import BaseModel


class DashboardKpis(BaseModel):
    total_firs: int
    active_investigations: int
    closed_cases: int
    crime_categories: int


class TrendPoint(BaseModel):
    period: str
    count: int


class DistrictCount(BaseModel):
    district: str
    count: int


class RecentFir(BaseModel):
    id: int
    fir_number: str
    title: str
    crime_type: str
    status: str
    district: str
    incident_date: date


class DashboardSummary(BaseModel):
    kpis: DashboardKpis
    crime_trend: list[TrendPoint]
    district_distribution: list[DistrictCount]
    recent_firs: list[RecentFir]
    priority_alerts: list[str]

