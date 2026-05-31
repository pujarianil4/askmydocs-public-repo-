"use client";

import { useState } from "react";

export default function ShareLinkCard({ shareToken }: { shareToken: string }) {
  const shareUrl = typeof window !== "undefined"
    ? `${window.location.origin}/shared/${shareToken}`
    : `http://localhost:3000/shared/${shareToken}`;
  const [copied, setCopied] = useState(false);

  function copy() {
    navigator.clipboard.writeText(shareUrl);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  }

  return (
    <div className="bg-gradient-to-r from-blue-50 to-cyan-50 border border-blue-200 rounded-2xl p-6 mb-6">
      <h3 className="font-bold text-blue-800 mb-1">🔗 Your Public Share Link</h3>
      <p className="text-sm text-blue-600 mb-4">Anyone with this link can chat with your PDFs — read-only, no login needed.</p>
      <div className="flex gap-2">
        <input
          readOnly
          value={shareUrl}
          className="flex-1 px-4 py-2 rounded-xl border border-blue-200 bg-white text-sm text-slate-600 outline-none"
        />
        <button
          onClick={copy}
          className="px-4 py-2 rounded-xl bg-blue-600 text-white text-sm font-semibold hover:bg-blue-700 transition"
        >
          {copied ? "Copied!" : "Copy"}
        </button>
      </div>
    </div>
  );
}
