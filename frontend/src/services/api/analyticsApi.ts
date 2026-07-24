import { apiClient } from "./client";
import type { ApiResponse } from "../../types/api";
import type { AnalyticsSummary, IntelligenceAnalytics } from "../../types/analytics";

export async function fetchAnalyticsSummary(): Promise<AnalyticsSummary> {
  const response = await apiClient.get<ApiResponse<AnalyticsSummary>>("/analytics/summary");
  return response.data.data;
}

export async function fetchIntelligenceAnalytics(): Promise<IntelligenceAnalytics> {
  const response = await apiClient.get<ApiResponse<IntelligenceAnalytics>>("/analytics/intelligence");
  return response.data.data;
}
