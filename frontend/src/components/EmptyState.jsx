export default function EmptyState({ title, body }) {
  return (
    <div className="rounded border border-dashed border-slate-300 bg-white p-4">
      <h2 className="text-base font-semibold">{title}</h2>
      <p className="mt-2 text-sm text-slate-600">{body}</p>
    </div>
  );
}

