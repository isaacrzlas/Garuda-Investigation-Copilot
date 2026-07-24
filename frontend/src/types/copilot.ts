export interface CopilotRequest {
  message: string;
  conversation_id?: number;
  language: "en" | "kn";
}

export interface EvidenceReference {
  source_type: string;
  identifier: string;
  description: string;
}

export interface InvestigativeLead {
  title: string;
  rationale: string;
  evidence: EvidenceReference[];
  verification_notice: string;
}

export interface CopilotResponse {
  conversation_id: number;
  executive_summary: string;
  key_findings: string[];
  supporting_evidence: EvidenceReference[];
  reasoning: string[];
  related_cases: string[];
  related_people: string[];
  related_locations: string[];
  potential_investigative_leads: InvestigativeLead[];
  confidence_level: string;
  limitations: string[];
  suggested_next_actions: string[];
  source_breakdown: Record<string, string>;
}

export interface ConversationRead {
  id: number;
  title: string;
  language: string;
  context_summary: string;
  updated_at: string;
}

export interface ConversationMessageRead {
  id: number;
  sender: string;
  content: string;
  source_type: string;
  evidence_json: string;
  created_at: string;
}

export interface ConversationTranscript {
  conversation: ConversationRead;
  messages: ConversationMessageRead[];
  audit_metadata: Record<string, string>;
}
