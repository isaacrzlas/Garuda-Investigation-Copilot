import json
from datetime import datetime, timezone

from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.config.settings import get_settings
from app.models.case import CrimeCase
from app.models.conversation import Conversation, ConversationMessage
from app.schemas.ai import ConversationMessageRead, ConversationRead, ConversationTranscript, CopilotRequest, CopilotResponse, EvidenceReference
from app.utils.pdf import PdfDocument, render_text_pdf


class CopilotService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.settings = get_settings()

    def handle_message(self, request: CopilotRequest) -> CopilotResponse:
        conversation = self._get_or_create_conversation(request)
        self._store_message(conversation.id, "user", request.message, "user_input", [])

        response = self._build_transparent_response(conversation.id, request.message)
        self._store_message(
            conversation.id,
            "garuda",
            response.model_dump_json(),
            "ai_generated_summary",
            [evidence.model_dump() for evidence in response.supporting_evidence],
        )
        return response

    def list_conversations(self) -> list[ConversationRead]:
        conversations = self.db.scalars(select(Conversation).order_by(Conversation.updated_at.desc()).limit(50)).all()
        return [
            ConversationRead(
                id=conversation.id,
                title=conversation.title,
                language=conversation.language,
                context_summary=conversation.context_summary,
                updated_at=conversation.updated_at.isoformat(),
            )
            for conversation in conversations
        ]

    def get_transcript(self, conversation_id: int) -> ConversationTranscript | None:
        conversation = self.db.get(Conversation, conversation_id)
        if not conversation:
            return None
        return ConversationTranscript(
            conversation=ConversationRead(
                id=conversation.id,
                title=conversation.title,
                language=conversation.language,
                context_summary=conversation.context_summary,
                updated_at=conversation.updated_at.isoformat(),
            ),
            messages=[
                ConversationMessageRead(
                    id=message.id,
                    sender=message.sender,
                    content=message.content,
                    source_type=message.source_type,
                    evidence_json=message.evidence_json,
                    created_at=message.created_at.isoformat(),
                )
                for message in conversation.messages
            ],
            audit_metadata={
                "exported_at": datetime.now(timezone.utc).isoformat(),
                "export_notice": "Printable transcript for official review. Validate AI-generated hypotheses before operational use.",
            },
        )

    def get_transcript_pdf(self, conversation_id: int) -> bytes | None:
        transcript = self.get_transcript(conversation_id)
        if not transcript:
            return None

        lines = [
            "GARUDA CONVERSATION TRANSCRIPT",
            "",
            f"Conversation: {transcript.conversation.title}",
            f"Language: {transcript.conversation.language}",
            f"Last updated: {transcript.conversation.updated_at}",
            f"Exported at: {transcript.audit_metadata.get('exported_at', '')}",
            "",
            transcript.audit_metadata.get("export_notice", ""),
            "",
            "MESSAGES",
            "",
        ]

        for message in transcript.messages:
            lines.extend(
                [
                    f"{message.sender.upper()} | {message.source_type} | {message.created_at}",
                    *self._format_message_for_export(message),
                    "",
                ]
            )

        return render_text_pdf(PdfDocument(title=transcript.conversation.title, lines=lines))

    def _get_or_create_conversation(self, request: CopilotRequest) -> Conversation:
        if request.conversation_id:
            conversation = self.db.get(Conversation, request.conversation_id)
            if conversation:
                return conversation
        conversation = Conversation(title=self._derive_title(request.message), language=request.language)
        self.db.add(conversation)
        self.db.commit()
        self.db.refresh(conversation)
        return conversation

    def _store_message(
        self,
        conversation_id: int,
        sender: str,
        content: str,
        source_type: str,
        evidence: list[dict[str, object]],
    ) -> None:
        self.db.add(
            ConversationMessage(
                conversation_id=conversation_id,
                sender=sender,
                content=content,
                source_type=source_type,
                evidence_json=json.dumps(evidence),
            )
        )
        self.db.commit()

    def _build_transparent_response(self, conversation_id: int, message: str) -> CopilotResponse:
        normalized = message.lower()
        language = self._detect_language(message)
        if "recent" in normalized and not any(term in normalized for term in ["district", "karnataka", "mysuru", "bengaluru"]):
            return CopilotResponse(
                conversation_id=conversation_id,
                executive_summary=self._localize("I need one clarification before retrieving recent cases.", language),
                key_findings=["The request uses 'recent' without a district, date range, or statewide scope."],
                supporting_evidence=[],
                reasoning=["Garuda asks for clarification when scope is ambiguous to avoid incorrect assumptions."],
                related_cases=[],
                related_people=[],
                related_locations=[],
                potential_investigative_leads=[],
                confidence_level="High",
                limitations=["No database query was executed because the request scope is ambiguous."],
                suggested_next_actions=["Specify a district, date range, or statewide scope for recent cases."],
                source_breakdown={
                    "database_facts": "None retrieved.",
                    "backend_analytics": "None calculated.",
                    "ai_summary": "Clarification generated from conversation policy.",
                    "ai_hypothesis": "None.",
                },
            )

        matching_cases = self._find_relevant_cases(normalized)
        evidence = self._case_evidence(matching_cases)
        if not evidence:
            evidence = [
                EvidenceReference(
                    source_type="system_policy",
                    identifier="GARUDA_EXPLAINABILITY_STANDARD",
                    description="Responses must separate facts, analytics, summaries, hypotheses, confidence, and limitations.",
                )
            ]
        case_labels = [case.fir_number for case in matching_cases]
        people = sorted({entity.name for case in matching_cases for entity in case.entities if entity.entity_type == "Person"})
        locations = sorted({case.district for case in matching_cases})
        return CopilotResponse(
            conversation_id=conversation_id,
            executive_summary=self._localize(
                f"Garuda found {len(matching_cases)} evidence-backed case reference(s) related to this query."
                if matching_cases
                else "Garuda recorded the investigation question and is ready to connect it to search, analytics, and evidence modules.",
                language,
            ),
            key_findings=[
                f"{len(matching_cases)} matching FIR record(s) were found." if matching_cases else "No FIR records were retrieved for this query yet.",
                "AI-generated leads will remain hypotheses requiring human verification.",
            ],
            supporting_evidence=evidence,
            reasoning=[
                "The backend searched FIR number, title, summary, district, crime type, and modus operandi fields.",
                "Results are returned as supporting evidence rather than unsupported conclusions.",
            ],
            related_cases=case_labels,
            related_people=people,
            related_locations=locations,
            potential_investigative_leads=[],
            confidence_level="Medium" if matching_cases else "Low",
            limitations=[
                "This response is limited to records currently loaded in PostgreSQL.",
                "Gemini requires GEMINI_API_KEY configuration before generative provider calls can be enabled.",
            ],
            suggested_next_actions=[
                "Use Investigation Search to retrieve FIRs with structured filters.",
                "Ask a scoped question such as 'Show robberies in Mysuru after January'.",
            ],
            source_breakdown={
                "database_facts": f"{len(matching_cases)} case record(s) retrieved." if matching_cases else "No case facts were retrieved for this message.",
                "backend_analytics": "No analytics were calculated for this message.",
                "ai_summary": "Generated by Garuda's copilot service using the explainability response schema.",
                "ai_hypothesis": "None.",
            },
        )

    def _derive_title(self, message: str) -> str:
        cleaned = " ".join(message.strip().split())
        return cleaned[:80] if cleaned else "Untitled investigation"

    def _find_relevant_cases(self, normalized_message: str) -> list[CrimeCase]:
        terms = [term for term in ["mysuru", "bengaluru", "dharwad", "mangaluru", "robbery", "burglary", "cyber", "fraud", "narcotics"] if term in normalized_message]
        if not terms:
            return []
        conditions = []
        for term in terms:
            pattern = f"%{term}%"
            conditions.extend(
                [
                    CrimeCase.fir_number.ilike(pattern),
                    CrimeCase.title.ilike(pattern),
                    CrimeCase.summary.ilike(pattern),
                    CrimeCase.district.ilike(pattern),
                    CrimeCase.crime_type.ilike(pattern),
                    CrimeCase.modus_operandi.ilike(pattern),
                ]
            )
        return list(self.db.scalars(select(CrimeCase).where(or_(*conditions)).limit(10)).all())

    def _case_evidence(self, cases: list[CrimeCase]) -> list[EvidenceReference]:
        return [
            EvidenceReference(
                source_type="FIR",
                identifier=case.fir_number,
                description=f"{case.crime_type} in {case.district} on {case.incident_date}: {case.summary}",
            )
            for case in cases
        ]

    def _detect_language(self, message: str) -> str:
        return "kn" if any("\u0c80" <= char <= "\u0cff" for char in message) else "en"

    def _localize(self, text: str, language: str) -> str:
        if language != "kn":
            return text
        return f"{text}\n\nKannada mode is active. Full Kannada generative wording will be used when Gemini is configured."

    def _format_message_for_export(self, message: ConversationMessageRead) -> list[str]:
        if message.sender != "garuda":
            return message.content.splitlines() or [message.content]
        try:
            payload = json.loads(message.content)
        except json.JSONDecodeError:
            return message.content.splitlines() or [message.content]

        if not isinstance(payload, dict):
            return [message.content]

        exported: list[str] = []
        summary = payload.get("executive_summary")
        if isinstance(summary, str):
            exported.extend(["Executive summary:", summary, ""])

        for label, key in [
            ("Key findings", "key_findings"),
            ("Reasoning", "reasoning"),
            ("Related cases", "related_cases"),
            ("Related people", "related_people"),
            ("Related locations", "related_locations"),
            ("Limitations", "limitations"),
            ("Suggested next actions", "suggested_next_actions"),
        ]:
            values = payload.get(key)
            if isinstance(values, list) and values:
                exported.append(f"{label}:")
                exported.extend(f"- {value}" for value in values if isinstance(value, str))
                exported.append("")

        evidence = payload.get("supporting_evidence")
        if isinstance(evidence, list) and evidence:
            exported.append("Supporting evidence:")
            for item in evidence:
                if isinstance(item, dict):
                    source_type = item.get("source_type", "source")
                    identifier = item.get("identifier", "unknown")
                    description = item.get("description", "")
                    exported.append(f"- {source_type} {identifier}: {description}")
            exported.append("")

        source_breakdown = payload.get("source_breakdown")
        if isinstance(source_breakdown, dict):
            exported.append("Source breakdown:")
            for key, value in source_breakdown.items():
                if isinstance(key, str) and isinstance(value, str):
                    exported.append(f"- {key}: {value}")

        return exported or [message.content]
