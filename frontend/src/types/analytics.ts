export interface NamedCount {
  name: string;
  count: number;
}

export interface AnalyticsSummary {
  crime_type_frequency: NamedCount[];
  district_distribution: NamedCount[];
  investigation_status: NamedCount[];
  monthly_trends: NamedCount[];
}

export interface Hotspot {
  district: string;
  latitude: number | null;
  longitude: number | null;
  crime_count: number;
  dominant_crime_type: string;
  explanation: string;
  confidence_level: string;
}

export interface EarlyWarning {
  title: string;
  district: string;
  signal_type: string;
  confidence_score: number;
  explanation: string;
  limitations: string[];
}

export interface IntelligenceAnalytics {
  summary: AnalyticsSummary;
  hotspots: Hotspot[];
  early_warnings: EarlyWarning[];
}
