import { useQuery } from "@tanstack/react-query";

import { SectionHeader } from "../../components/ui/SectionHeader";
import { StatusMessage } from "../../components/ui/StatusMessage";
import { fetchIntelligenceAnalytics } from "../../services/api/analyticsApi";
import type { NamedCount } from "../../types/analytics";

function CountList({ title, items }: { title: string; items: NamedCount[] }) {
  return (
    <section className="rounded-md border border-stone-300 bg-white p-5 shadow-panel">
      <h3 className="text-base font-semibold">{title}</h3>
      <div className="mt-4 space-y-3">
        {items.map((item) => (
          <div key={item.name}>
            <div className="mb-1 flex justify-between text-sm">
              <span>{item.name}</span>
              <span className="font-semibold">{item.count}</span>
            </div>
            <div className="h-2 rounded-full bg-stone-100">
              <div className="h-2 rounded-full bg-garuda" style={{ width: `${Math.min(100, item.count * 12)}%` }} />
            </div>
          </div>
        ))}
      </div>
    </section>
  );
}

export function AnalyticsPage() {
  const { data, isLoading, isError } = useQuery({
    queryKey: ["analytics-intelligence"],
    queryFn: fetchIntelligenceAnalytics
  });

  if (isLoading) {
    return <StatusMessage title="Loading analytics" message="Calculating deterministic crime trends and distributions from backend services." />;
  }

  if (isError || !data) {
    return <StatusMessage title="Analytics unavailable" message="The analytics service could not return summary intelligence." />;
  }

  return (
    <div>
      <SectionHeader
        eyebrow="Crime Analytics"
        title="Backend-computed crime intelligence"
        description="Analytics are calculated by backend services and later explained by AI without replacing deterministic statistical logic."
      />
      <div className="grid gap-4 lg:grid-cols-2">
        <CountList title="Crime type frequency" items={data.summary.crime_type_frequency} />
        <CountList title="District distribution" items={data.summary.district_distribution} />
        <CountList title="Investigation status" items={data.summary.investigation_status} />
        <CountList title="Monthly trends" items={data.summary.monthly_trends} />
      </div>
      <section className="mt-5 grid gap-4 lg:grid-cols-2">
        <div className="rounded-md border border-stone-300 bg-white p-5 shadow-panel">
          <h3 className="text-base font-semibold">Hotspot detection</h3>
          <div className="mt-4 space-y-3">
            {data.hotspots.map((hotspot) => (
              <article key={hotspot.district} className="rounded-md border border-stone-200 p-3">
                <div className="flex justify-between gap-3 text-sm">
                  <span className="font-semibold">{hotspot.district}</span>
                  <span>{hotspot.crime_count} incidents</span>
                </div>
                <p className="mt-2 text-sm text-stone-600">{hotspot.explanation}</p>
                <p className="mt-1 text-xs text-stone-500">Dominant type: {hotspot.dominant_crime_type} | Confidence: {hotspot.confidence_level}</p>
              </article>
            ))}
          </div>
        </div>
        <div className="rounded-md border border-stone-300 bg-white p-5 shadow-panel">
          <h3 className="text-base font-semibold">Early warnings</h3>
          <div className="mt-4 space-y-3">
            {data.early_warnings.map((warning) => (
              <article key={`${warning.district}-${warning.title}`} className="rounded-md border border-stone-200 p-3">
                <div className="flex justify-between gap-3 text-sm">
                  <span className="font-semibold">{warning.title}</span>
                  <span>{Math.round(warning.confidence_score * 100)}%</span>
                </div>
                <p className="mt-2 text-sm text-stone-600">{warning.explanation}</p>
                <p className="mt-1 text-xs text-stone-500">Prediction, not confirmed incident. {warning.signal_type}</p>
              </article>
            ))}
          </div>
        </div>
      </section>
    </div>
  );
}
