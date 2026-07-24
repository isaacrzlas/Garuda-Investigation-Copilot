interface KpiCardProps {
  label: string;
  value: number;
  helper: string;
}

export function KpiCard({ label, value, helper }: KpiCardProps) {
  return (
    <div className="rounded-md border border-stone-300 bg-white p-4 shadow-panel">
      <p className="text-sm text-stone-600">{label}</p>
      <p className="mt-2 text-3xl font-semibold text-ink">{value.toLocaleString()}</p>
      <p className="mt-2 text-xs text-stone-500">{helper}</p>
    </div>
  );
}

