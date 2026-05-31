"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useAuth } from "@/lib/auth";

export default function Navbar() {
  const { user, logout } = useAuth();
  const router = useRouter();

  function handleLogout() {
    logout();
    router.push("/");
  }

  return (
    <nav className="sticky top-0 z-50 flex items-center justify-between px-16 py-4 bg-white/85 backdrop-blur-md border-b border-cyan-100">
      <Link href="/" className="text-2xl font-black bg-gradient-to-r from-blue-600 to-cyan-400 bg-clip-text text-transparent">
        📝 AskMyDocs
      </Link>

      <div className="flex items-center gap-3">
        {user ? (
          <>
            <span className="text-sm text-slate-500">{user.email}</span>
            <Link href="/chat" className="px-5 py-2 rounded-lg border border-blue-600 text-blue-600 text-sm font-semibold hover:bg-blue-50 transition">
              💬 Chat
            </Link>
            <Link href="/documents" className="px-5 py-2 rounded-lg bg-gradient-to-r from-blue-600 to-cyan-400 text-white text-sm font-semibold shadow-md hover:opacity-90 transition">
              📂 Documents
            </Link>
            <button
              onClick={handleLogout}
              className="px-5 py-2 rounded-lg border border-slate-200 text-sm font-semibold text-slate-600 hover:bg-slate-50 transition"
            >
              Logout
            </button>
          </>
        ) : (
          <>
            <Link href="/login" className="px-5 py-2 rounded-lg border border-blue-600 text-blue-600 text-sm font-semibold hover:bg-blue-50 transition">
              Login
            </Link>
            <Link href="/login" className="px-5 py-2 rounded-lg bg-gradient-to-r from-blue-600 to-cyan-400 text-white text-sm font-semibold shadow-md hover:opacity-90 transition">
              ✨ Get Started
            </Link>
          </>
        )}
      </div>
    </nav>
  );
}
