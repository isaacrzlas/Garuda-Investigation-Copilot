from pydantic import BaseModel


class AnalyticsFilters(BaseModel):
    district: str | None = None
    police_station: str | None = None
    crime_type: str | None = None
    status: str | None = None


class NamedCount(BaseModel):
    name: str
    count: int


class AnalyticsSummary(BaseModel):
    crime_type_frequency: list[NamedCount]
    district_distribution: list[NamedCount]
    investigation_status: list[NamedCount]
    monthly_trends: list[NamedCount]


class Hotspot(BaseModel):
    district: str
    latitude: float | None
    longitude: float | None
    crime_count: int
    dominant_crime_type: str
    explanation: str
    confidence_level: str


class EarlyWarning(BaseModel):
    title: str
    district: str
    signal_type: str
    confidence_score: float
    explanation: str
    limitations: list[str]


class IntelligenceAnalytics(BaseModel):
    summary: AnalyticsSummary
    hotspots: list[Hotspot]
    early_warnings: list[EarlyWarning]
