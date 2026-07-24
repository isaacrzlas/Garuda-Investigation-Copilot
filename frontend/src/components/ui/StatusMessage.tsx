interface StatusMessageProps {
  title: string;
  message: string;
}

export function StatusMessage({ title, message }: StatusMessageProps) {
  return (
    <div className="rounded-md border border-stone-300 bg-white p-5 shadow-panel">
      <h3 className="text-sm font-semibold text-ink">{title}</h3>
      <p className="mt-2 text-sm text-stone-600">{message}</p>
    </div>
  );
}

