"use client";

import { motion } from "framer-motion";
import { fadeUp, staggerContainer, slideLeft } from "@/lib/animations";
import Link from "next/link";

export default function ShareSpotlight() {
  return (
    <section className="px-6 md:px-16 py-24 bg-gradient-to-br from-blue-50 to-cyan-50 overflow-hidden">
      <div className="max-w-6xl mx-auto grid grid-cols-1 lg:grid-cols-2 gap-16 items-center">
        {/* Left — mockup */}
        <motion.div
          variants={slideLeft}
          initial="hidden"
          whileInView="visible"
          viewport={{ once: true, margin: "-80px" }}
        >
          <div className="bg-white rounded-2xl shadow-xl border border-blue-100 overflow-hidden">
            <div className="bg-slate-900 px-5 py-3 flex items-center gap-3">
              <span className="text-white font-bold text-sm">📝 AskMyDocs</span>
              <span className="ml-auto text-xs text-slate-400 bg-slate-800 px-2 py-0.5 rounded-full">Read-only</span>
            </div>
            <div className="px-5 py-4 border-b border-slate-100 flex items-center gap-3">
              <div className="w-9 h-9 rounded-full bg-gradient-to-br from-blue-600 to-cyan-400 flex items-center justify-center text-white font-black text-sm">
                A
              </div>
              <div>
                <div className="text-xs text-slate-400">Shared by</div>
                <div className="text-sm font-bold text-slate-800">anil@company.com</div>
              </div>
              <motion.div
                initial={{ scale: 0 }}
                whileInView={{ scale: 1 }}
                viewport={{ once: true }}
                transition={{ delay: 0.5, type: "spring" }}
                className="ml-auto flex items-center gap-1 text-xs px-2.5 py-1 rounded-full bg-blue-50 text-blue-600 border border-blue-100"
              >
                🔒 Password protected
              </motion.div>
            </div>
            <div className="px-5 py-4 space-y-3">
              <div className="flex justify-end">
                <div className="bg-gradient-to-br from-blue-600 to-cyan-500 text-white text-xs px-3 py-2 rounded-xl rounded-br-sm">
                  What&apos;s the refund policy?
                </div>
              </div>
              <div className="flex justify-start">
                <div className="bg-slate-50 border border-slate-100 text-slate-700 text-xs px-3 py-2 rounded-xl rounded-bl-sm max-w-[85%]">
                  Refunds are available within 30 days of purchase with a valid receipt.
                </div>
              </div>
            </div>
          </div>
        </motion.div>

        {/* Right — text */}
        <motion.div
          variants={staggerContainer}
          initial="hidden"
          whileInView="visible"
          viewport={{ once: true, margin: "-80px" }}
        >
          <motion.span variants={fadeUp} className="inline-block px-3 py-1 rounded-full text-xs font-bold uppercase tracking-widest text-blue-600 bg-blue-100 border border-blue-200 mb-6">
            Public Sharing
          </motion.span>
          <motion.h2 variants={fadeUp} className="text-4xl md:text-5xl font-black text-slate-900 leading-tight mb-6 tracking-tight">
            Share your knowledge base.{" "}
            <span className="bg-gradient-to-r from-blue-600 to-cyan-400 bg-clip-text text-transparent">
              Publicly.
            </span>
          </motion.h2>
          <motion.p variants={fadeUp} className="text-slate-500 mb-8 leading-relaxed">
            Every account gets a unique share link. Send it to a client, a colleague, or the world. They chat with your documents — you stay in control.
          </motion.p>
          <motion.ul variants={staggerContainer} className="space-y-3 mb-10">
            {[
              "No login needed for the recipient",
              "Read-only — they can ask, not upload",
              "Optional password protection",
            ].map((b, i) => (
              <motion.li key={i} variants={fadeUp} className="flex items-center gap-3 text-sm text-slate-600">
                <motion.span
                  initial={{ scale: 0 }}
                  whileInView={{ scale: 1 }}
                  viewport={{ once: true }}
                  transition={{ delay: 0.2 + i * 0.1, type: "spring", stiffness: 200 }}
                  className="text-green-500 font-bold text-base"
                >
                  ✓
                </motion.span>
                {b}
              </motion.li>
            ))}
          </motion.ul>
          <motion.div variants={fadeUp}>
            <Link
              href="/login"
              className="inline-block px-8 py-4 rounded-xl bg-gradient-to-r from-blue-600 to-cyan-400 text-white font-bold text-lg shadow-lg hover:opacity-90 hover:-translate-y-0.5 transition-all"
            >
              Create your share link →
            </Link>
          </motion.div>
        </motion.div>
      </div>
    </section>
  );
}
