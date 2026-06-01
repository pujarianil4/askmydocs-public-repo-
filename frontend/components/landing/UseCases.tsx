"use client";

import { motion } from "framer-motion";
import { fadeUp, staggerContainer } from "@/lib/animations";

const CASES = [
  {
    emoji: "📖",
    accent: "border-blue-400",
    persona: "Researchers",
    headline: "Read smarter, not longer.",
    body: "Upload papers and reports. Ask for methodology, pull quotes, compare findings. Every answer shows the exact page.",
    features: ["Source citations", "Multiple formats", "Multi-PDF"],
  },
  {
    emoji: "🏢",
    accent: "border-indigo-400",
    persona: "Businesses",
    headline: "Deploy a support bot in minutes.",
    body: "Upload your docs, embed the widget, go live. Customers get answers. Your team gets fewer tickets.",
    features: ["Embed widget", "API access", "Workspaces"],
  },
  {
    emoji: "⚖️",
    accent: "border-violet-400",
    persona: "Legal & Finance",
    headline: "Find the clause. Verify the source.",
    body: "Ask contracts, filings, and reports precise questions. Confidence scores tell you when to double-check.",
    features: ["Source citations", "Confidence score", "Password links"],
  },
  {
    emoji: "🎓",
    accent: "border-cyan-400",
    persona: "Students",
    headline: "Study with a tutor that never sleeps.",
    body: "Upload textbooks, lecture notes, research papers. Ask questions naturally. The chat remembers what you've discussed.",
    features: ["Auto summary", "Chat history", "Multi-PDF"],
  },
];

export default function UseCases() {
  return (
    <section className="px-6 md:px-16 py-24 bg-white" id="use-cases">
      <motion.div
        variants={staggerContainer}
        initial="hidden"
        whileInView="visible"
        viewport={{ once: true, margin: "-80px" }}
        className="max-w-5xl mx-auto"
      >
        <motion.p variants={fadeUp} className="text-center text-xs font-bold uppercase tracking-widest text-blue-500 mb-3">
          Use Cases
        </motion.p>
        <motion.h2 variants={fadeUp} className="text-center text-4xl md:text-5xl font-black text-slate-900 mb-4 tracking-tight">
          Built for everyone who works with documents.
        </motion.h2>
        <motion.p variants={fadeUp} className="text-center text-slate-500 mb-16 max-w-lg mx-auto">
          From students to enterprises — if you have documents, AskMyDocs has you covered.
        </motion.p>

        <motion.div variants={staggerContainer} className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {CASES.map((c) => (
            <motion.div
              key={c.persona}
              variants={fadeUp}
              whileHover={{ y: -4 }}
              className={`bg-white border-t-4 ${c.accent} border-x border-b border-slate-100 rounded-2xl p-8 shadow-sm transition-shadow hover:shadow-md`}
            >
              <div className="text-3xl mb-3">{c.emoji}</div>
              <div className="text-xs font-bold uppercase tracking-widest text-slate-400 mb-2">{c.persona}</div>
              <h3 className="text-xl font-black text-slate-900 mb-3">{c.headline}</h3>
              <p className="text-sm text-slate-500 leading-relaxed mb-5">{c.body}</p>
              <motion.div variants={staggerContainer} className="flex flex-wrap gap-2">
                {c.features.map((f) => (
                  <motion.span
                    key={f}
                    variants={fadeUp}
                    className="text-xs px-3 py-1 rounded-full bg-slate-50 border border-slate-200 text-slate-600 font-medium"
                  >
                    {f}
                  </motion.span>
                ))}
              </motion.div>
            </motion.div>
          ))}
        </motion.div>
      </motion.div>
    </section>
  );
}
