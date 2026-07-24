import { apiClient } from "./client";
import type { ApiResponse } from "../../types/api";
import type { ConversationRead, ConversationTranscript, CopilotRequest, CopilotResponse } from "../../types/copilot";

export async function askCopilot(payload: CopilotRequest): Promise<CopilotResponse> {
  const response = await apiClient.post<ApiResponse<CopilotResponse>>("/copilot/query", payload);
  return response.data.data;
}

export async function fetchConversations(): Promise<ConversationRead[]> {
  const response = await apiClient.get<ApiResponse<ConversationRead[]>>("/copilot/conversations");
  return response.data.data;
}

export async function fetchTranscript(conversationId: number): Promise<ConversationTranscript> {
  const response = await apiClient.get<ApiResponse<ConversationTranscript>>(`/copilot/conversations/${conversationId}/transcript`);
  return response.data.data;
}

export async function downloadTranscriptPdf(conversationId: number): Promise<Blob> {
  const response = await apiClient.get<Blob>(`/copilot/conversations/${conversationId}/pdf`, {
    responseType: "blob"
  });
  return response.data;
}
