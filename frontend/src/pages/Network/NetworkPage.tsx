import { useQuery } from "@tanstack/react-query";

import { SectionHeader } from "../../components/ui/SectionHeader";
import { StatusMessage } from "../../components/ui/StatusMessage";
import { fetchNetworkGraph } from "../../services/api/networkApi";

export function NetworkPage() {
  const { data, isLoading, isError } = useQuery({
    queryKey: ["network-graph"],
    queryFn: fetchNetworkGraph
  });

  if (isLoading) {
    return <StatusMessage title="Loading network" message="Building evidence-backed relationships from FIR entities." />;
  }

  if (isError || !data) {
    return <StatusMessage title="Network unavailable" message="The backend could not generate the relationship graph. Check database setup." />;
  }

  return (
    <div>
      <SectionHeader
        eyebrow="Crime Network"
        title="Evidence-backed relationship exploration"
        description="This module will use Cytoscape.js to expose FIR, accused, victim, witness, vehicle, phone, address, and financial-account relationships."
      />
      <section className="grid gap-4 xl:grid-cols-[1fr_360px]">
        <div className="relative min-h-[520px] overflow-hidden rounded-md border border-stone-300 bg-white p-6 shadow-panel">
          <div className="absolute inset-0 bg-[radial-gradient(circle_at_center,#d6d3d1_1px,transparent_1px)] [background-size:24px_24px]" />
          <div className="relative grid min-h-[470px] place-items-center">
            {data.nodes.slice(0, 18).map((node, index) => {
              const angle = (index / Math.max(1, data.nodes.length)) * Math.PI * 2;
              const radius = node.node_type === "FIR" ? 150 : 215;
              const x = Math.cos(angle) * radius;
              const y = Math.sin(angle) * radius;
              return (
                <div
                  key={node.id}
                  className={[
                    "absolute flex h-20 w-20 items-center justify-center rounded-full border p-2 text-center text-[11px] font-semibold shadow-panel",
                    node.node_type === "FIR" ? "border-garuda bg-teal-50 text-garuda" : "border-stone-300 bg-white text-ink"
                  ].join(" ")}
                  style={{ transform: `translate(${x}px, ${y}px)` }}
                  title={`${node.node_type} | evidence count ${node.evidence_count}`}
                >
                  {node.label}
                </div>
              );
            })}
            <div className="relative z-10 rounded-md bg-ink px-4 py-2 text-sm font-semibold text-white">Garuda Network</div>
          </div>
        </div>
        <aside className="rounded-md border border-stone-300 bg-white p-5 shadow-panel">
          <h3 className="font-semibold">Relationship evidence</h3>
          <div className="mt-4 max-h-[480px] space-y-3 overflow-auto">
            {data.edges.map((edge) => (
              <article key={edge.id} className="rounded-md border border-stone-200 p-3 text-sm">
                <p className="font-semibold">{edge.relationship_type}</p>
                <p className="mt-1 text-stone-600">Confidence: {edge.confidence_level}</p>
                <p className="mt-1 text-xs text-stone-500">Evidence: {edge.evidence.join(", ")}</p>
              </article>
            ))}
          </div>
        </aside>
      </section>
    </div>
  );
}
