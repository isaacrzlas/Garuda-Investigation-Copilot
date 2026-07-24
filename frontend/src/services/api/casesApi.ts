import { apiClient } from "./client";
import type { ApiResponse, PaginatedResponse } from "../../types/api";
import type { CaseSearchParams, CrimeCase, CrimeCaseListItem } from "../../types/cases";

export async function searchCases(params: CaseSearchParams): Promise<PaginatedResponse<CrimeCaseListItem>> {
  const response = await apiClient.get<ApiResponse<PaginatedResponse<CrimeCaseListItem>>>("/cases", { params });
  return response.data.data;
}

export async function fetchCase(caseId: string): Promise<CrimeCase> {
  const response = await apiClient.get<ApiResponse<CrimeCase>>(`/cases/${caseId}`);
  return response.data.data;
}

