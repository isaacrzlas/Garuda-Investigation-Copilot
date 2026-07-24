import { apiClient } from "./client";
import type { ApiResponse } from "../../types/api";
import type { NetworkGraph } from "../../types/network";

export async function fetchNetworkGraph(): Promise<NetworkGraph> {
  const response = await apiClient.get<ApiResponse<NetworkGraph>>("/network/graph");
  return response.data.data;
}
