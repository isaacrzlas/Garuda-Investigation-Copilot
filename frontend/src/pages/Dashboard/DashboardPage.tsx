import { useQuery } from "@tanstack/react-query";
import { Link } from "react-router-dom";

import { KpiCard } from "../../components/ui/KpiCard";
import { SectionHeader } from "../../components/ui/SectionHeader";
import { StatusMessage } from "../../components/ui/StatusMessage";
import { fetchDashboardSummary } from "../../services/api/dashboardApi";

export function DashboardPage() {
  const { data, isLoading, isError } = useQuery({
    queryKey: ["dashboard-summary"],
    queryFn: fetchDashboardSummary
  });

  if (isLoading) {
    return <StatusMessage title="Loading command center" message="Retrieving current FIRs, activity, and priority alerts." />;
  }

  if (isError || !data) {
    return <StatusMessage title="Dashboard unavailable" message="The backend could not return dashboard intelligence. Check API and database configuration." />;
  }

  return (
    <div>
      <SectionHeader
        eyebrow="Command Center Dashboard"
        title="Current crime intelligence overview"
        description="A concise operational view for supervisors and investigators, with drill-down paths into cases, analytics, and alerts."
      />
      <section className="grid gap-4 md:grid-cols-2 xl:grid-cols-4" aria-label="Dashboard KPIs">
        <KpiCard label="Total FIRs" value={data.kpis.total_firs} helper="Records available for investigation search" />
        <KpiCard label="Active Investigations" value={data.kpis.active_investigations} helper="Open cases requiring follow-up" />
        <KpiCard label="Closed Cases" value={data.kpis.closed_cases} helper="Resolved or administratively closed cases" />
        <KpiCard label="Crime Categories" value={data.kpis.crime_categories} helper="Distinct categories in the dataset" />
      </section>

      <section className="mt-6 grid gap-4 xl:grid-cols-3">
        <div className="rounded-md border border-stone-300 bg-white p-5 shadow-panel xl:col-span-2">
          <h3 className="text-base font-semibold">Recent FIRs</h3>
          <div className="mt-4 overflow-x-auto">
            <table className="min-w-full text-left text-sm">
              <thead className="border-b border-stone-200 text-xs uppercase text-stone-500">
                <tr>
                  <th className="py-2 pr-4">FIR</th>
                  <th className="py-2 pr-4">Case</th>
                  <th className="py-2 pr-4">District</th>
                  <th className="py-2 pr-4">Status</th>
                  <th className="py-2 pr-4">Date</th>
                </tr>
              </thead>
              <tbody>
                {data.recent_firs.map((fir) => (
                  <tr key={fir.id} className="border-b border-stone-100">
                    <td className="py-3 pr-4 font-medium text-garuda">
                      <Link to={`/cases/${fir.id}`}>{fir.fir_number}</Link>
                    </td>
                    <td className="py-3 pr-4">{fir.title}</td>
                    <td className="py-3 pr-4">{fir.district}</td>
                    <td className="py-3 pr-4">{fir.status}</td>
                    <td className="py-3 pr-4">{fir.incident_date}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
        <div className="rounded-md border border-stone-300 bg-white p-5 shadow-panel">
          <h3 className="text-base font-semibold">Priority alerts</h3>
          <ul className="mt-4 space-y-3 text-sm text-stone-700">
            {data.priority_alerts.map((alert) => (
              <li key={alert} className="border-l-4 border-warning pl-3">
                {alert}
              </li>
            ))}
          </ul>
        </div>
      </section>
    </div>
  );
}

