from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.case import CrimeCase
from app.schemas.dashboard import DashboardKpis, DashboardSummary, DistrictCount, RecentFir, TrendPoint


class DashboardService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_summary(self) -> DashboardSummary:
        total_firs = self.db.scalar(select(func.count(CrimeCase.id))) or 0
        active = self.db.scalar(select(func.count(CrimeCase.id)).where(CrimeCase.status != "Closed")) or 0
        closed = self.db.scalar(select(func.count(CrimeCase.id)).where(CrimeCase.status == "Closed")) or 0
        categories = self.db.scalar(select(func.count(func.distinct(CrimeCase.crime_type)))) or 0

        trends = self.db.execute(
            select(func.to_char(CrimeCase.incident_date, "YYYY-MM").label("period"), func.count(CrimeCase.id))
            .group_by("period")
            .order_by("period")
            .limit(12)
        ).all()
        districts = self.db.execute(
            select(CrimeCase.district, func.count(CrimeCase.id))
            .group_by(CrimeCase.district)
            .order_by(func.count(CrimeCase.id).desc())
            .limit(8)
        ).all()
        recent = self.db.scalars(select(CrimeCase).order_by(CrimeCase.incident_date.desc()).limit(8)).all()

        priority_alerts = self._build_priority_alerts(total_firs=total_firs, active=active)
        return DashboardSummary(
            kpis=DashboardKpis(
                total_firs=total_firs,
                active_investigations=active,
                closed_cases=closed,
                crime_categories=categories,
            ),
            crime_trend=[TrendPoint(period=row[0], count=row[1]) for row in trends],
            district_distribution=[DistrictCount(district=row[0], count=row[1]) for row in districts],
            recent_firs=[
                RecentFir(
                    id=case.id,
                    fir_number=case.fir_number,
                    title=case.title,
                    crime_type=case.crime_type,
                    status=case.status,
                    district=case.district,
                    incident_date=case.incident_date,
                )
                for case in recent
            ],
            priority_alerts=priority_alerts,
        )

    def _build_priority_alerts(self, total_firs: int, active: int) -> list[str]:
        alerts: list[str] = []
        if total_firs == 0:
            alerts.append("No FIR data has been loaded. Import seed data before demonstration.")
        if active > 0:
            alerts.append(f"{active} active investigations require review and prioritization.")
        return alerts

