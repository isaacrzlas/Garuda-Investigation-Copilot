export interface CaseEntity {
  id: number;
  entity_type: string;
  role: string;
  name: string;
  identifier: string | null;
  details: string;
}

export interface CrimeCaseListItem {
  id: number;
  fir_number: string;
  title: string;
  crime_type: string;
  status: string;
  district: string;
  police_station: string;
  investigating_officer: string;
  incident_date: string;
  summary: string;
}

export interface CrimeCase extends CrimeCaseListItem {
  latitude: number | null;
  longitude: number | null;
  acts_sections: string;
  modus_operandi: string;
  entities: CaseEntity[];
}

export interface CaseSearchParams {
  query?: string;
  district?: string;
  police_station?: string;
  crime_type?: string;
  status?: string;
  page?: number;
  page_size?: number;
}

