"use client";

import { useEffect, useRef, useState } from "react";
import { useRouter } from "next/navigation";
import { useAuth } from "@/lib/auth";
import { documentsApi, type DocumentInfo } from "@/lib/api";
import DocumentList from "@/components/DocumentList";
import ShareLinkCard from "@/components/ShareLinkCard";

export default function DocumentsPage() {
  const { user, isLoading } = useAuth();
  const router = useRouter();
  const [docs, setDocs] = useState<DocumentInfo[]>([]);
  const [uploading, setUploading] = useState(false);
  const [status, setStatus] = useState<{ type: "success" | "error"; msg: string } | null>(null);
  const fileRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    if (!isLoading && !user) router.replace("/login");
  }, [user, isLoading, router]);

  useEffect(() => {
    if (user) documentsApi.list().then(setDocs).catch(console.error);
  }, [user]);

  if (isLoading || !user) return null;

  async function handleUpload() {
    const files = Array.from(fileRef.current?.files ?? []);
    if (!files.length) return;
    setUploading(true);
    setStatus(null);
    try {
      const res = await documentsApi.upload(files);
      setStatus({ type: "success", msg: `✅ Indexed ${res.num_chunks} chunks from ${res.num_files} file(s).` });
      const updated = await documentsApi.list();
      setDocs(updated);
      if (fileRef.current) fileRef.current.value = "";
    } catch (err: unknown) {
      setStatus({ type: "error", msg: err instanceof Error ? err.message : "Upload failed" });
    } finally {
      setUploading(false);
    }
  }

  async function handleDelete() {
    if (!confirm("Delete all documents? This cannot be undone.")) return;
    try {
      await documentsApi.deleteAll();
      setDocs([]);
      setStatus({ type: "success", msg: "Knowledge base cleared." });
    } catch (err: unknown) {
      setStatus({ type: "error", msg: err instanceof Error ? err.message : "Delete failed" });
    }
  }

  return (
    <div className="max-w-3xl mx-auto px-6 py-10">
      <div className="bg-gradient-to-r from-blue-600 to-cyan-400 rounded-2xl px-8 py-8 mb-8 text-white shadow-xl">
        <h1 className="text-3xl font-black mb-1">📂 My Documents</h1>
        <p className="text-white/80">Upload PDFs to build your personal knowledge base and chat with them.</p>
      </div>

      <ShareLinkCard shareToken={user.share_token} />

      {/* Upload */}
      <div className="bg-white rounded-2xl border border-blue-50 shadow-sm p-6 mb-5">
        <h2 className="font-bold text-slate-900 mb-1">Upload PDFs</h2>
        <p className="text-sm text-slate-500 mb-4">Upload one or more PDF files to add to your knowledge base.</p>
        <input ref={fileRef} type="file" accept=".pdf" multiple className="text-sm text-slate-600 mb-4 block" />
        <button
          onClick={handleUpload}
          disabled={uploading}
          className="w-full py-3 rounded-xl bg-gradient-to-r from-blue-600 to-cyan-400 text-white font-bold shadow hover:opacity-90 disabled:opacity-60 transition"
        >
          {uploading ? "Processing..." : "⚙️ Process & Index PDFs"}
        </button>
      </div>

      {status && (
        <div className={`text-sm rounded-xl px-4 py-3 mb-5 border ${status.type === "success" ? "bg-green-50 border-green-100 text-green-700" : "bg-red-50 border-red-100 text-red-700"}`}>
          {status.msg}
        </div>
      )}

      {/* Docs */}
      <div className="bg-white rounded-2xl border border-blue-50 shadow-sm p-6 mb-5">
        <h2 className="font-bold text-slate-900 mb-1">📚 Indexed Documents</h2>
        <p className="text-sm text-slate-500 mb-4">All PDFs currently in your knowledge base.</p>
        <DocumentList docs={docs} />
      </div>

      {/* Danger zone */}
      <div className="bg-red-50 rounded-2xl border border-red-100 p-6">
        <h2 className="font-bold text-red-700 mb-1">🗑️ Clear Knowledge Base</h2>
        <p className="text-sm text-red-500 mb-4">Permanently delete all indexed documents.</p>
        <button
          onClick={handleDelete}
          className="w-full py-3 rounded-xl border-2 border-red-300 text-red-600 font-bold hover:bg-red-100 transition"
        >
          Delete All & Reset
        </button>
      </div>
    </div>
  );
}
