"use client";

import { motion } from "framer-motion";
import Link from "next/link";
import { fadeUp, staggerContainer, slideRight } from "@/lib/animations";

export default function Hero() {
  return (
    <section className="relative overflow-hidden px-6 md:px-16 py-24 md:py-32">
      {/* Background */}
      <div className="absolute inset-0 -z-10">
        <div className="absolute inset-0 bg-[radial-gradient(ellipse_80%_50%_at_50%_-10%,rgba(37,99,235,0.12),transparent)]" />
        <div className="dot-grid absolute inset-0 opacity-30" />
      </div>

      <div className="max-w-7xl mx-auto grid grid-cols-1 lg:grid-cols-2 gap-16 items-center">
        {/* Left — text */}
        <motion.div variants={staggerContainer} initial="hidden" animate="visible">
          <motion.span
            variants={fadeUp}
            className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full text-xs font-bold uppercase tracking-widest text-blue-600 bg-blue-50 border border-blue-100 mb-6"
          >
            ✦ AI-Powered Document Intelligence
          </motion.span>

          <motion.h1
            variants={fadeUp}
            className="text-5xl md:text-6xl font-black tracking-tight text-slate-900 leading-[1.1] mb-5"
          >
            Your documents,<br />
            <span className="bg-gradient-to-r from-blue-600 to-cyan-400 bg-clip-text text-transparent">
              finally answerable.
            </span>
          </motion.h1>

          <motion.p variants={fadeUp} className="text-xl text-slate-500 leading-relaxed mb-8 max-w-lg">
            Upload any document. Ask questions in plain language. Get cited, confident answers — then share your knowledge base with anyone.
          </motion.p>

          <motion.div variants={fadeUp} className="flex flex-wrap gap-4 mb-6">
            <Link
              href="/login"
              className="px-8 py-4 rounded-xl bg-gradient-to-r from-blue-600 to-cyan-400 text-white font-bold text-lg shadow-lg hover:opacity-90 hover:-translate-y-0.5 transition-all"
            >
              Start for free →
            </Link>
            <a
              href="#how-it-works"
              className="px-8 py-4 rounded-xl border-2 border-slate-200 text-slate-700 font-bold text-lg hover:border-blue-300 hover:text-blue-600 transition-all"
            >
              See how it works
            </a>
          </motion.div>

          <motion.p variants={fadeUp} className="text-sm text-slate-400">
            No credit card · PDF, Word, PowerPoint & more · Instant answers
          </motion.p>
        </motion.div>

        {/* Right — floating UI mockup */}
        <motion.div
          variants={slideRight}
          initial="hidden"
          animate="visible"
          className="relative flex justify-center lg:justify-end"
        >
          <motion.div
            animate={{ y: [0, -12, 0] }}
            transition={{ duration: 6, repeat: Infinity, ease: "easeInOut" }}
            className="relative"
          >
            {/* Main chat card */}
            <div className="bg-white rounded-2xl shadow-2xl border border-slate-100 p-6 w-full max-w-md">
              <div className="flex items-center gap-3 mb-4 pb-4 border-b border-slate-100">
                <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-blue-600 to-cyan-400 flex items-center justify-center text-white text-xs font-bold">
                  A
                </div>
                <div>
                  <div className="text-sm font-semibold text-slate-800">AskMyDocs</div>
                  <div className="text-xs text-slate-400">3 documents indexed</div>
                </div>
                <div className="ml-auto w-2 h-2 rounded-full bg-green-400" />
              </div>

              <div className="space-y-3 mb-4">
                <div className="flex justify-end">
                  <div className="bg-gradient-to-br from-blue-600 to-cyan-500 text-white text-sm px-4 py-2.5 rounded-2xl rounded-br-sm max-w-[80%]">
                    What are the key risks in section 4?
                  </div>
                </div>
                <div className="flex justify-start">
                  <div className="bg-slate-50 border border-slate-100 text-slate-800 text-sm px-4 py-2.5 rounded-2xl rounded-bl-sm max-w-[85%]">
                    Section 4 highlights three key risks: regulatory non-compliance, data privacy exposure, and vendor lock-in.
                  </div>
                </div>
              </div>

              <motion.div
                variants={staggerContainer}
                initial="hidden"
                animate="visible"
                className="flex gap-2 flex-wrap"
              >
                {["report.pdf · p.12", "report.pdf · p.34"].map((src) => (
                  <motion.span
                    key={src}
                    variants={fadeUp}
                    className="text-xs px-2.5 py-1 rounded-full bg-blue-50 text-blue-600 border border-blue-100"
                  >
                    📄 {src}
                  </motion.span>
                ))}
              </motion.div>
            </div>

            {/* Floating badge top-left */}
            <motion.div
              initial={{ opacity: 0, scale: 0.8, x: -10 }}
              animate={{ opacity: 1, scale: 1, x: 0 }}
              transition={{ delay: 1, type: "spring", stiffness: 120 }}
              className="absolute -top-4 -left-4 bg-white rounded-xl shadow-lg border border-slate-100 px-3 py-2 flex items-center gap-2"
            >
              <span className="text-green-500 text-sm">✓</span>
              <span className="text-xs font-semibold text-slate-700">3 docs indexed</span>
            </motion.div>

            {/* Floating badge bottom-right */}
            <motion.div
              initial={{ opacity: 0, scale: 0.8, x: 10 }}
              animate={{ opacity: 1, scale: 1, x: 0 }}
              transition={{ delay: 1.2, type: "spring", stiffness: 120 }}
              className="absolute -bottom-4 -right-4 bg-white rounded-xl shadow-lg border border-slate-100 px-3 py-2 flex items-center gap-2"
            >
              <span className="text-blue-500 text-sm">📄</span>
              <span className="text-xs font-semibold text-slate-700">Source cited · p.12</span>
            </motion.div>
          </motion.div>
        </motion.div>
      </div>
    </section>
  );
}
