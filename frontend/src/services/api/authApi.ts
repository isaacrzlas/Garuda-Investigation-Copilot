import { apiClient } from "./client";
import type { ApiResponse } from "../../types/api";
import type { LoginResponse, User } from "../../types/auth";

export async function login(email: string, password: string): Promise<LoginResponse> {
  const response = await apiClient.post<ApiResponse<LoginResponse>>("/auth/login", { email, password });
  window.localStorage.setItem("garuda_access_token", response.data.data.access_token);
  return response.data.data;
}

export async function fetchCurrentUser(): Promise<User> {
  const response = await apiClient.get<ApiResponse<User>>("/auth/me");
  return response.data.data;
}

export function logout(): void {
  window.localStorage.removeItem("garuda_access_token");
}
