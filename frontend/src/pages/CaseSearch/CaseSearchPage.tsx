import { FormEvent, useState } from "react";
import { useQuery } from "@tanstack/react-query";
import { Link } from "react-router-dom";

import { SectionHeader } from "../../components/ui/SectionHeader";
import { StatusMessage } from "../../components/ui/StatusMessage";
import { searchCases } from "../../services/api/casesApi";

export function CaseSearchPage() {
  const [query, setQuery] = useState("");
  const [submittedQuery, setSubmittedQuery] = useState("");

  const { data, isLoading, isError } = useQuery({
    queryKey: ["cases", submittedQuery],
    queryFn: () => searchCases({ query: submittedQuery || undefined, page: 1, page_size: 20 })
  });

  function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setSubmittedQuery(query.trim());
  }

  return (
    <div>
      <SectionHeader
        eyebrow="Investigation Search"
        title="Retrieve cases with structured and natural language search"
        description="Search FIRs, summaries, modus operandi, districts, and investigation status while preserving pagination and evidence traceability."
      />
      <form onSubmit={handleSubmit} className="mb-5 flex flex-col gap-3 rounded-md border border-stone-300 bg-white p-4 shadow-panel md:flex-row">
        <input
          className="focus-ring min-h-11 flex-1 rounded-md border border-stone-300 px-3 py-2 text-sm"
          value={query}
          onChange={(event) => setQuery(event.target.value)}
          placeholder="Example: robberies in Mysuru involving repeat offenders"
          aria-label="Investigation search query"
        />
        <button className="focus-ring rounded-md bg-garuda px-5 py-2 text-sm font-semibold text-white" type="submit">
          Search
        </button>
      </form>

      {isLoading && <StatusMessage title="Searching cases" message="Retrieving matching FIRs with safe filters." />}
      {isError && <StatusMessage title="Search unavailable" message="The backend could not complete this case search." />}

      {data && (
        <div className="rounded-md border border-stone-300 bg-white shadow-panel">
          <div className="border-b border-stone-200 px-4 py-3 text-sm text-stone-600">
            {data.pagination.total.toLocaleString()} matching cases
          </div>
          <div className="divide-y divide-stone-200">
            {data.items.map((item) => (
              <article key={item.id} className="p-4">
                <div className="flex flex-col gap-2 md:flex-row md:items-start md:justify-between">
                  <div>
                    <Link className="font-semibold text-garuda" to={`/cases/${item.id}`}>
                      {item.fir_number} - {item.title}
                    </Link>
                    <p className="mt-2 max-w-4xl text-sm leading-6 text-stone-600">{item.summary}</p>
                  </div>
                  <span className="rounded-md bg-stone-100 px-3 py-1 text-xs font-semibold text-stone-700">{item.status}</span>
                </div>
                <dl className="mt-3 grid gap-2 text-xs text-stone-600 md:grid-cols-4">
                  <div>Crime: {item.crime_type}</div>
                  <div>District: {item.district}</div>
                  <div>Station: {item.police_station}</div>
                  <div>Date: {item.incident_date}</div>
                </dl>
              </article>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

