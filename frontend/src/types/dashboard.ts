export interface DashboardKpis {
  total_firs: number;
  active_investigations: number;
  closed_cases: number;
  crime_categories: number;
}

export interface TrendPoint {
  period: string;
  count: number;
}

export interface DistrictCount {
  district: string;
  count: number;
}

export interface RecentFir {
  id: number;
  fir_number: string;
  title: string;
  crime_type: string;
  status: string;
  district: string;
  incident_date: string;
}

export interface DashboardSummary {
  kpis: DashboardKpis;
  crime_trend: TrendPoint[];
  district_distribution: DistrictCount[];
  recent_firs: RecentFir[];
  priority_alerts: string[];
}

