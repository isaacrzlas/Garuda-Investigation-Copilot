import { SectionHeader } from "../../components/ui/SectionHeader";
import { StatusMessage } from "../../components/ui/StatusMessage";

export function SettingsPage() {
  return (
    <div>
      <SectionHeader
        eyebrow="Settings"
        title="Governance-ready platform settings"
        description="Settings will later support roles, audit views, language preferences, and provider configuration without changing feature modules."
      />
      <StatusMessage
        title="Configuration is environment-driven"
        message="Backend secrets, database URLs, and AI provider keys are read from environment variables rather than hardcoded in application code."
      />
    </div>
  );
}

