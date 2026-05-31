import type { DocumentInfo } from "@/lib/api";

export default function DocumentList({ docs }: { docs: DocumentInfo[] }) {
  if (docs.length === 0) {
    return <p className="text-center text-slate-400 text-sm py-6">No documents indexed yet.</p>;
  }
  return (
    <ul className="space-y-2">
      {docs.map((d) => (
        <li key={d.name} className="flex items-center justify-between px-4 py-3 bg-slate-50 rounded-xl border border-slate-100">
          <span className="text-sm font-semibold text-slate-800">📄 {d.name}</span>
          <span className="text-xs font-bold px-3 py-1 rounded-full bg-blue-50 text-blue-600 border border-blue-100">
            {d.chunks} chunks
          </span>
        </li>
      ))}
    </ul>
  );
}
