"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import { shareApi, type HistoryMessage } from "@/lib/api";
import ChatWindow from "@/components/ChatWindow";
import Link from "next/link";

export default function SharedPage() {
  const { token } = useParams<{ token: string }>();
  const [ownerEmail, setOwnerEmail] = useState<string | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    if (!token) { setError("No share token provided."); return; }
    shareApi
      .getInfo(token)
      .then((r) => setOwnerEmail(r.owner_email))
      .catch(() => setError("Invalid or expired share link."));
  }, [token]);

  if (error) {
    return (
      <div className="flex flex-col items-center justify-center min-h-[60vh] gap-4">
        <p className="text-red-500 font-semibold">{error}</p>
        <Link href="/" className="text-blue-600 text-sm underline">Go home</Link>
      </div>
    );
  }

  if (!ownerEmail) {
    return (
      <div className="flex items-center justify-center min-h-[60vh] text-slate-400 animate-pulse">
        Loading...
      </div>
    );
  }

  async function handleSend(question: string, history: HistoryMessage[]): Promise<string> {
    const res = await shareApi.chat(token, question, history);
    return res.answer;
  }

  const avatarLetter = ownerEmail[0].toUpperCase();

  return (
    <div className="flex flex-col h-[calc(100vh-72px)]">
      <div className="flex-shrink-0 bg-gradient-to-b from-sky-50 to-transparent px-6 py-8">
        <div className="max-w-3xl mx-auto">
          {/* Owner card */}
          <div className="flex items-center gap-4 bg-white border border-blue-100 rounded-2xl px-5 py-4 mb-6 shadow-sm">
            <div className="w-10 h-10 rounded-full bg-gradient-to-br from-blue-600 to-cyan-400 flex items-center justify-center text-white font-black text-lg flex-shrink-0">
              {avatarLetter}
            </div>
            <div className="min-w-0">
              <p className="text-xs text-slate-400 font-medium uppercase tracking-wide mb-0.5">Shared by</p>
              <p className="text-sm font-bold text-slate-800 truncate">{ownerEmail}</p>
            </div>
            <div className="ml-auto flex-shrink-0">
              <span className="text-xs font-semibold px-3 py-1 rounded-full bg-blue-50 text-blue-600 border border-blue-100">
                Read-only
              </span>
            </div>
          </div>

          <h1 className="text-2xl font-black text-slate-900 mb-1 text-center">
            💬 Shared{" "}
            <span className="bg-gradient-to-r from-blue-600 to-cyan-400 bg-clip-text text-transparent">
              Knowledge Base
            </span>
          </h1>
          <p className="text-sm text-slate-400 text-center">
            No login needed ·{" "}
            <Link href="/login" className="text-blue-600 underline">Create your own →</Link>
          </p>
        </div>
      </div>
      <div className="flex-1 min-h-0">
        <ChatWindow
          onSend={handleSend}
          placeholder="Ask something about these documents..."
        />
      </div>
    </div>
  );
}
