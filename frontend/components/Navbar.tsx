"use client";

import { motion, useScroll, useMotionValueEvent } from "framer-motion";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { useState } from "react";
import { useAuth } from "@/lib/auth";

export default function Navbar() {
  const { user, logout } = useAuth();
  const router = useRouter();
  const { scrollY } = useScroll();
  const [scrolled, setScrolled] = useState(false);

  useMotionValueEvent(scrollY, "change", (y) => {
    setScrolled(y > 20);
  });

  function handleLogout() {
    logout();
    router.push("/");
  }

  return (
    <motion.nav
      initial={{ y: -80, opacity: 0 }}
      animate={{ y: 0, opacity: 1 }}
      transition={{ duration: 0.5, ease: "easeOut" }}
      className={`sticky top-0 z-50 transition-all duration-300 ${
        scrolled
          ? "bg-white/90 backdrop-blur-xl shadow-lg shadow-slate-200/50 border-b border-slate-100"
          : "bg-white/60 backdrop-blur-md border-b border-transparent"
      }`}
    >
      <div className="max-w-7xl mx-auto px-6 md:px-12 flex items-center justify-between h-16">

        {/* Logo */}
        <Link href="/" className="flex items-center gap-2 group">
          <motion.div
            whileHover={{ rotate: [0, -10, 10, 0], scale: 1.1 }}
            transition={{ duration: 0.4 }}
            className="w-8 h-8 rounded-lg bg-gradient-to-br from-blue-600 to-cyan-400 flex items-center justify-center text-white text-sm font-black shadow-md shadow-blue-200"
          >
            A
          </motion.div>
          <span className="text-lg font-black bg-gradient-to-r from-blue-600 to-cyan-500 bg-clip-text text-transparent tracking-tight">
            AskMyDocs
          </span>
        </Link>

        {/* Center nav links — only on landing (unauthenticated) */}
        {!user && (
          <div className="hidden md:flex items-center gap-1">
            {[
              { label: "Features", href: "/#features" },
              { label: "How it Works", href: "/#how-it-works" },
              { label: "For Business", href: "/#for-business" },
              { label: "Use Cases", href: "/#use-cases" },
            ].map((item) => (
              <motion.a
                key={item.label}
                href={item.href}
                whileHover={{ y: -1 }}
                className="relative px-4 py-2 text-sm font-medium text-slate-500 hover:text-slate-900 transition-colors group"
              >
                {item.label}
                <span className="absolute inset-x-4 -bottom-px h-px bg-gradient-to-r from-blue-500 to-cyan-400 scale-x-0 group-hover:scale-x-100 transition-transform origin-left" />
              </motion.a>
            ))}
          </div>
        )}

        {/* Right — auth state */}
        <div className="flex items-center gap-3">
          {user ? (
            <>
              {/* User pill */}
              <div className="hidden sm:flex items-center gap-2 px-3 py-1.5 rounded-full bg-slate-100 border border-slate-200">
                <div className="w-5 h-5 rounded-full bg-gradient-to-br from-blue-500 to-cyan-400 flex items-center justify-center text-white text-xs font-black">
                  {user.email[0].toUpperCase()}
                </div>
                <span className="text-xs font-medium text-slate-600 max-w-[140px] truncate">{user.email}</span>
              </div>

              <motion.div whileHover={{ y: -1 }}>
                <Link
                  href="/chat"
                  className="flex items-center gap-1.5 px-4 py-2 rounded-full border border-blue-200 text-blue-600 text-sm font-semibold hover:bg-blue-50 hover:border-blue-400 transition-all"
                >
                  <span>💬</span> Chat
                </Link>
              </motion.div>

              <motion.div whileHover={{ y: -1 }}>
                <Link
                  href="/documents"
                  className="flex items-center gap-1.5 px-4 py-2 rounded-full bg-gradient-to-r from-blue-600 to-cyan-500 text-white text-sm font-semibold shadow-md shadow-blue-200 hover:shadow-lg hover:shadow-blue-300 transition-all"
                >
                  <span>📂</span> Documents
                </Link>
              </motion.div>

              <button
                onClick={handleLogout}
                className="px-4 py-2 rounded-full text-sm font-medium text-slate-400 hover:text-slate-700 hover:bg-slate-100 transition-all"
              >
                Logout
              </button>
            </>
          ) : (
            <>
              <motion.div whileHover={{ y: -1 }}>
                <Link
                  href="/login"
                  className="px-4 py-2 rounded-full text-sm font-semibold text-slate-600 hover:text-slate-900 hover:bg-slate-100 transition-all"
                >
                  Sign in
                </Link>
              </motion.div>

              <motion.div
                whileHover={{ scale: 1.04, y: -1 }}
                whileTap={{ scale: 0.97 }}
              >
                <Link
                  href="/login"
                  className="relative flex items-center gap-2 px-5 py-2 rounded-full bg-gradient-to-r from-blue-600 to-cyan-500 text-white text-sm font-bold shadow-lg shadow-blue-300/50 overflow-hidden group"
                >
                  {/* Shine sweep on hover */}
                  <span className="absolute inset-0 bg-gradient-to-r from-transparent via-white/20 to-transparent -translate-x-full group-hover:translate-x-full transition-transform duration-500" />
                  <span>✨</span>
                  <span>Get Started</span>
                </Link>
              </motion.div>
            </>
          )}
        </div>
      </div>

      {/* Gradient bottom border that appears on scroll */}
      <motion.div
        initial={{ scaleX: 0, opacity: 0 }}
        animate={{ scaleX: scrolled ? 1 : 0, opacity: scrolled ? 1 : 0 }}
        transition={{ duration: 0.3 }}
        className="absolute bottom-0 left-0 right-0 h-px bg-gradient-to-r from-transparent via-blue-400/50 to-transparent origin-center"
      />
    </motion.nav>
  );
}
