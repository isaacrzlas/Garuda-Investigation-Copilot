from sqlalchemy import Select, func, or_, select
from sqlalchemy.orm import Session

from app.models.case import CrimeCase
from app.schemas.cases import CaseSearchFilters


class CaseService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def search_cases(self, filters: CaseSearchFilters) -> tuple[list[CrimeCase], int]:
        statement = self._apply_filters(select(CrimeCase), filters).order_by(CrimeCase.incident_date.desc())
        total_statement = self._apply_filters(select(func.count(CrimeCase.id)), filters)
        total = self.db.scalar(total_statement) or 0
        offset = (filters.page - 1) * filters.page_size
        cases = list(self.db.scalars(statement.offset(offset).limit(filters.page_size)).all())
        return cases, total

    def get_case(self, case_id: int) -> CrimeCase | None:
        return self.db.get(CrimeCase, case_id)

    def _apply_filters(self, statement: Select[tuple[CrimeCase]], filters: CaseSearchFilters) -> Select[tuple[CrimeCase]]:
        if filters.query:
            query = f"%{filters.query.lower()}%"
            statement = statement.where(
                or_(
                    func.lower(CrimeCase.fir_number).like(query),
                    func.lower(CrimeCase.title).like(query),
                    func.lower(CrimeCase.summary).like(query),
                    func.lower(CrimeCase.crime_type).like(query),
                    func.lower(CrimeCase.status).like(query),
                    func.lower(CrimeCase.district).like(query),
                    func.lower(CrimeCase.police_station).like(query),
                    func.lower(CrimeCase.investigating_officer).like(query),
                    func.lower(CrimeCase.modus_operandi).like(query),
                )
            )
        if filters.district:
            statement = statement.where(CrimeCase.district == filters.district)
        if filters.police_station:
            statement = statement.where(CrimeCase.police_station == filters.police_station)
        if filters.crime_type:
            statement = statement.where(CrimeCase.crime_type == filters.crime_type)
        if filters.status:
            statement = statement.where(CrimeCase.status == filters.status)
        if filters.start_date:
            statement = statement.where(CrimeCase.incident_date >= filters.start_date)
        if filters.end_date:
            statement = statement.where(CrimeCase.incident_date <= filters.end_date)
        return statement
