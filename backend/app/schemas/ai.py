from pydantic import BaseModel, Field


class CopilotRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    conversation_id: int | None = None
    language: str = Field(default="en", pattern="^(en|kn)$")


class EvidenceReference(BaseModel):
    source_type: str
    identifier: str
    description: str


class InvestigativeLead(BaseModel):
    title: str
    rationale: str
    evidence: list[EvidenceReference]
    verification_notice: str = (
        "This is an AI-generated investigative hypothesis based on available evidence "
        "and requires human verification."
    )


class CopilotResponse(BaseModel):
    conversation_id: int
    executive_summary: str
    key_findings: list[str]
    supporting_evidence: list[EvidenceReference]
    reasoning: list[str]
    related_cases: list[str]
    related_people: list[str]
    related_locations: list[str]
    potential_investigative_leads: list[InvestigativeLead]
    confidence_level: str
    limitations: list[str]
    suggested_next_actions: list[str]
    source_breakdown: dict[str, str]


class ConversationMessageRead(BaseModel):
    id: int
    sender: str
    content: str
    source_type: str
    evidence_json: str
    created_at: str


class ConversationRead(BaseModel):
    id: int
    title: str
    language: str
    context_summary: str
    updated_at: str


class ConversationTranscript(BaseModel):
    conversation: ConversationRead
    messages: list[ConversationMessageRead]
    audit_metadata: dict[str, str]
