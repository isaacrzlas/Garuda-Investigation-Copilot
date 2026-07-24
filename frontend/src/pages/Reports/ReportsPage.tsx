import { SectionHeader } from "../../components/ui/SectionHeader";
import { StatusMessage } from "../../components/ui/StatusMessage";

export function ReportsPage() {
  return (
    <div>
      <SectionHeader
        eyebrow="Reports"
        title="Professional investigation reports"
        description="Reports will include executive summary, evidence, visualizations, findings, recommendations, and PDF-ready formatting."
      />
      <StatusMessage
        title="Report contracts are next"
        message="The backend already has a report model. The next slice should add report generation services and PDF export."
      />
    </div>
  );
}

