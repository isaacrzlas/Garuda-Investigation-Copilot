import { useQuery } from "@tanstack/react-query";
import { Link, useParams } from "react-router-dom";

import { SectionHeader } from "../../components/ui/SectionHeader";
import { StatusMessage } from "../../components/ui/StatusMessage";
import { fetchCase } from "../../services/api/casesApi";

export function CaseDetailsPage() {
  const { caseId } = useParams();
  const { data, isLoading, isError } = useQuery({
    queryKey: ["case", caseId],
    queryFn: () => fetchCase(caseId ?? ""),
    enabled: Boolean(caseId)
  });

  if (isLoading) {
    return <StatusMessage title="Loading case" message="Retrieving FIR information, entities, evidence, and investigation context." />;
  }

  if (isError || !data) {
    return <StatusMessage title="Case unavailable" message="The selected case could not be loaded." />;
  }

  return (
    <div>
      <SectionHeader
        eyebrow="Case Details"
        title={`${data.fir_number} - ${data.title}`}
        description="A case-level investigation workspace with FIR facts, linked entities, location, sections, and related intelligence paths."
      />
      <section className="grid gap-4 xl:grid-cols-3">
        <div className="rounded-md border border-stone-300 bg-white p-5 shadow-panel xl:col-span-2">
          <h3 className="text-base font-semibold">FIR information</h3>
          <p className="mt-3 text-sm leading-6 text-stone-700">{data.summary}</p>
          <dl className="mt-5 grid gap-3 text-sm md:grid-cols-2">
            <div><dt className="font-semibold">Crime type</dt><dd>{data.crime_type}</dd></div>
            <div><dt className="font-semibold">Status</dt><dd>{data.status}</dd></div>
            <div><dt className="font-semibold">District</dt><dd>{data.district}</dd></div>
            <div><dt className="font-semibold">Police station</dt><dd>{data.police_station}</dd></div>
            <div><dt className="font-semibold">Investigating officer</dt><dd>{data.investigating_officer}</dd></div>
            <div><dt className="font-semibold">Incident date</dt><dd>{data.incident_date}</dd></div>
          </dl>
        </div>
        <div className="rounded-md border border-stone-300 bg-white p-5 shadow-panel">
          <h3 className="text-base font-semibold">Investigation actions</h3>
          <div className="mt-4 grid gap-2">
            <Link className="focus-ring rounded-md border border-stone-300 px-3 py-2 text-sm font-semibold" to="/network">Open network view</Link>
            <Link className="focus-ring rounded-md border border-stone-300 px-3 py-2 text-sm font-semibold" to="/analytics">View analytics</Link>
            <Link className="focus-ring rounded-md border border-stone-300 px-3 py-2 text-sm font-semibold" to="/reports">Generate report</Link>
          </div>
        </div>
      </section>

      <section className="mt-5 rounded-md border border-stone-300 bg-white p-5 shadow-panel">
        <h3 className="text-base font-semibold">Linked entities</h3>
        <div className="mt-4 grid gap-3 md:grid-cols-2 xl:grid-cols-3">
          {data.entities.map((entity) => (
            <article key={entity.id} className="rounded-md border border-stone-200 p-4">
              <p className="text-sm font-semibold">{entity.name}</p>
              <p className="mt-1 text-xs uppercase text-stone-500">{entity.role} - {entity.entity_type}</p>
              <p className="mt-2 text-sm text-stone-600">{entity.details || "No additional details recorded."}</p>
            </article>
          ))}
        </div>
      </section>
    </div>
  );
}

