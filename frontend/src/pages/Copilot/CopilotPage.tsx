import { FormEvent, useEffect, useMemo, useState } from "react";
import { useMutation, useQuery } from "@tanstack/react-query";

import { SectionHeader } from "../../components/ui/SectionHeader";
import { StatusMessage } from "../../components/ui/StatusMessage";
import { askCopilot, downloadTranscriptPdf, fetchConversations } from "../../services/api/copilotApi";
import type { CopilotResponse } from "../../types/copilot";
import { downloadBlob } from "../../utils/conversationExport";

type SupportedLanguage = "en" | "kn";

interface BrowserSpeechRecognition extends EventTarget {
  lang: string;
  interimResults: boolean;
  continuous: boolean;
  start: () => void;
  stop: () => void;
  onresult: ((event: SpeechRecognitionEventLike) => void) | null;
  onerror: (() => void) | null;
  onend: (() => void) | null;
}

interface SpeechRecognitionEventLike {
  results: ArrayLike<{ 0: { transcript: string } }>;
}

declare global {
  interface Window {
    SpeechRecognition?: new () => BrowserSpeechRecognition;
    webkitSpeechRecognition?: new () => BrowserSpeechRecognition;
  }
}

export function CopilotPage() {
  const [message, setMessage] = useState("Show robberies in Mysuru");
  const [language, setLanguage] = useState<SupportedLanguage>("en");
  const [conversationId, setConversationId] = useState<number | undefined>();
  const [responses, setResponses] = useState<CopilotResponse[]>([]);
  const [voiceStatus, setVoiceStatus] = useState("Idle");
  const [exportStatus, setExportStatus] = useState<string | null>(null);

  const conversationsQuery = useQuery({
    queryKey: ["conversations"],
    queryFn: fetchConversations
  });

  const mutation = useMutation({
    mutationFn: askCopilot,
    onSuccess: (response) => {
      setConversationId(response.conversation_id);
      setResponses((current) => [...current, response]);
      speak(response.executive_summary);
      conversationsQuery.refetch();
    }
  });

  const speechSupported = useMemo(() => Boolean(window.SpeechRecognition ?? window.webkitSpeechRecognition), []);

  function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const trimmed = message.trim();
    if (!trimmed) {
      return;
    }
    mutation.mutate({ message: trimmed, conversation_id: conversationId, language });
    setMessage("");
  }

  function startVoiceInput() {
    const Recognition = window.SpeechRecognition ?? window.webkitSpeechRecognition;
    if (!Recognition) {
      setVoiceStatus("Voice input is not supported in this browser.");
      return;
    }
    const recognition = new Recognition();
    recognition.lang = language === "kn" ? "kn-IN" : "en-IN";
    recognition.interimResults = false;
    recognition.continuous = false;
    recognition.onresult = (event) => {
      const transcript = event.results[0]?.[0]?.transcript ?? "";
      setMessage(transcript);
      setVoiceStatus("Voice captured");
    };
    recognition.onerror = () => setVoiceStatus("Voice capture failed");
    recognition.onend = () => setVoiceStatus("Idle");
    setVoiceStatus("Listening");
    recognition.start();
  }

  function speak(text: string) {
    if (!window.speechSynthesis) {
      return;
    }
    const utterance = new SpeechSynthesisUtterance(text);
    utterance.lang = language === "kn" ? "kn-IN" : "en-IN";
    window.speechSynthesis.cancel();
    window.speechSynthesis.speak(utterance);
  }

  async function exportConversation() {
    if (!conversationId) {
      setExportStatus("Ask Garuda or select a conversation before exporting.");
      return;
    }
    try {
      setExportStatus("Preparing PDF transcript...");
      const pdf = await downloadTranscriptPdf(conversationId);
      downloadBlob(pdf, `garuda-conversation-${conversationId}.pdf`);
      setExportStatus("PDF transcript downloaded.");
    } catch (error) {
      setExportStatus(error instanceof Error ? error.message : "Export failed. Please try again.");
    }
  }

  useEffect(() => {
    if (message.match(/[\u0c80-\u0cff]/)) {
      setLanguage("kn");
    }
  }, [message]);

  return (
    <div>
      <SectionHeader
        eyebrow="Garuda AI Copilot"
        title="Evidence-backed investigation conversation"
        description="Ask natural language questions, preserve context, switch English/Kannada, use browser voice input, and export the conversation transcript."
      />

      <section className="grid gap-4 xl:grid-cols-[1fr_320px]">
        <div className="rounded-md border border-stone-300 bg-white p-5 shadow-panel">
          <form onSubmit={handleSubmit} className="space-y-3">
            <div className="flex flex-col gap-3 md:flex-row">
              <select
                className="focus-ring rounded-md border border-stone-300 px-3 py-2 text-sm"
                value={language}
                onChange={(event) => setLanguage(event.target.value as SupportedLanguage)}
                aria-label="Conversation language"
              >
                <option value="en">English</option>
                <option value="kn">Kannada</option>
              </select>
              <input
                className="focus-ring min-h-11 flex-1 rounded-md border border-stone-300 px-3 py-2 text-sm"
                value={message}
                onChange={(event) => setMessage(event.target.value)}
                placeholder="Ask about FIRs, suspects, districts, trends, or related cases"
                aria-label="Copilot message"
              />
            </div>
            <div className="flex flex-wrap gap-2">
              <button className="focus-ring rounded-md bg-garuda px-4 py-2 text-sm font-semibold text-white" type="submit" disabled={mutation.isPending}>
                {mutation.isPending ? "Analyzing" : "Ask Garuda"}
              </button>
              <button className="focus-ring rounded-md border border-stone-300 px-4 py-2 text-sm font-semibold" type="button" onClick={startVoiceInput}>
                {voiceStatus === "Listening" ? "Listening..." : "Use voice"}
              </button>
              <button className="focus-ring rounded-md border border-stone-300 px-4 py-2 text-sm font-semibold" type="button" onClick={exportConversation} disabled={!conversationId}>
                Export PDF
              </button>
            </div>
            <p className="text-xs text-stone-500">
              Voice: {speechSupported ? voiceStatus : "Unsupported by this browser"}
            </p>
            {exportStatus && <p className="text-xs font-medium text-garuda">{exportStatus}</p>}
          </form>

          <div className="mt-5 space-y-4">
            {mutation.isError && <StatusMessage title="Copilot unavailable" message="Garuda could not process this message. Check database and backend logs." />}
            {responses.map((response) => (
              <article key={`${response.conversation_id}-${response.executive_summary}-${response.related_cases.join(",")}`} className="rounded-md border border-stone-200 p-4">
                <div className="flex flex-col gap-2 md:flex-row md:items-center md:justify-between">
                  <h3 className="font-semibold">{response.executive_summary}</h3>
                  <span className="rounded-md bg-stone-100 px-3 py-1 text-xs font-semibold">Confidence: {response.confidence_level}</span>
                </div>
                <Section title="Key findings" items={response.key_findings} />
                <Section title="Reasoning" items={response.reasoning} />
                <Section title="Related cases" items={response.related_cases} />
                <Section title="Suggested next actions" items={response.suggested_next_actions} />
                <Section title="Limitations" items={response.limitations} />
              </article>
            ))}
          </div>
        </div>

        <aside className="rounded-md border border-stone-300 bg-white p-5 shadow-panel">
          <h3 className="font-semibold">Conversation history</h3>
          <div className="mt-3 space-y-2 text-sm">
            {conversationsQuery.data?.map((conversation) => (
              <button
                key={conversation.id}
                className="focus-ring block w-full rounded-md border border-stone-200 px-3 py-2 text-left hover:bg-stone-50"
                type="button"
                onClick={() => setConversationId(conversation.id)}
              >
                <span className="block font-medium">{conversation.title}</span>
                <span className="text-xs text-stone-500">{conversation.language} | {conversation.updated_at}</span>
              </button>
            ))}
          </div>
        </aside>
      </section>
    </div>
  );
}

function Section({ title, items }: { title: string; items: string[] }) {
  if (items.length === 0) {
    return null;
  }
  return (
    <div className="mt-3">
      <p className="text-xs font-semibold uppercase text-stone-500">{title}</p>
      <ul className="mt-1 list-disc space-y-1 pl-5 text-sm text-stone-700">
        {items.map((item) => (
          <li key={item}>{item}</li>
        ))}
      </ul>
    </div>
  );
}
