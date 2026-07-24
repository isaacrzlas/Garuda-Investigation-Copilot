from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.case import CrimeCase
from app.schemas.analytics import AnalyticsFilters, AnalyticsSummary, EarlyWarning, Hotspot, IntelligenceAnalytics, NamedCount


class AnalyticsService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_summary(self, filters: AnalyticsFilters) -> AnalyticsSummary:
        base_filters = []
        if filters.district:
            base_filters.append(CrimeCase.district == filters.district)
        if filters.police_station:
            base_filters.append(CrimeCase.police_station == filters.police_station)
        if filters.crime_type:
            base_filters.append(CrimeCase.crime_type == filters.crime_type)
        if filters.status:
            base_filters.append(CrimeCase.status == filters.status)

        return AnalyticsSummary(
            crime_type_frequency=self._count_by(CrimeCase.crime_type, base_filters),
            district_distribution=self._count_by(CrimeCase.district, base_filters),
            investigation_status=self._count_by(CrimeCase.status, base_filters),
            monthly_trends=self._monthly_trends(base_filters),
        )

    def get_intelligence(self, filters: AnalyticsFilters) -> IntelligenceAnalytics:
        summary = self.get_summary(filters)
        return IntelligenceAnalytics(
            summary=summary,
            hotspots=self.get_hotspots(filters),
            early_warnings=self.get_early_warnings(filters),
        )

    def get_hotspots(self, filters: AnalyticsFilters) -> list[Hotspot]:
        base_filters = []
        if filters.crime_type:
            base_filters.append(CrimeCase.crime_type == filters.crime_type)
        if filters.status:
            base_filters.append(CrimeCase.status == filters.status)
        statement = (
            select(
                CrimeCase.district,
                func.avg(CrimeCase.latitude),
                func.avg(CrimeCase.longitude),
                func.count(CrimeCase.id).label("crime_count"),
                func.min(CrimeCase.crime_type),
            )
            .where(*base_filters)
            .group_by(CrimeCase.district)
            .order_by(func.count(CrimeCase.id).desc())
            .limit(10)
        )
        hotspots: list[Hotspot] = []
        for district, latitude, longitude, crime_count, dominant in self.db.execute(statement).all():
            hotspots.append(
                Hotspot(
                    district=district,
                    latitude=float(latitude) if latitude is not None else None,
                    longitude=float(longitude) if longitude is not None else None,
                    crime_count=crime_count,
                    dominant_crime_type=dominant,
                    explanation=f"{district} has {crime_count} recorded incidents in the filtered dataset.",
                    confidence_level="Medium" if crime_count < 5 else "High",
                )
            )
        return hotspots

    def get_early_warnings(self, filters: AnalyticsFilters) -> list[EarlyWarning]:
        hotspots = self.get_hotspots(filters)
        warnings: list[EarlyWarning] = []
        for hotspot in hotspots[:5]:
            score = min(0.95, 0.45 + (hotspot.crime_count * 0.08))
            warnings.append(
                EarlyWarning(
                    title=f"Monitor {hotspot.district} for {hotspot.dominant_crime_type} activity",
                    district=hotspot.district,
                    signal_type="Emerging hotspot" if hotspot.crime_count >= 2 else "Low-volume observation",
                    confidence_score=round(score, 2),
                    explanation=(
                        f"Backend analytics detected concentrated {hotspot.dominant_crime_type} records in "
                        f"{hotspot.district}. This is an analytical observation, not a guaranteed prediction."
                    ),
                    limitations=[
                        "Seed or historical dataset size may be limited.",
                        "External factors such as events, patrol changes, and reporting delays are not modeled yet.",
                    ],
                )
            )
        return warnings

    def _count_by(self, column, filters: list[object]) -> list[NamedCount]:
        statement = select(column, func.count(CrimeCase.id)).where(*filters).group_by(column).order_by(func.count(CrimeCase.id).desc())
        return [NamedCount(name=row[0], count=row[1]) for row in self.db.execute(statement).all()]

    def _monthly_trends(self, filters: list[object]) -> list[NamedCount]:
        period = func.to_char(CrimeCase.incident_date, "YYYY-MM")
        statement = select(period, func.count(CrimeCase.id)).where(*filters).group_by(period).order_by(period)
        return [NamedCount(name=row[0], count=row[1]) for row in self.db.execute(statement).all()]
