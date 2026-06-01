"use client";

import { motion } from "framer-motion";
import { fadeUp, staggerContainer } from "@/lib/animations";

const FEATURES = [
  {
    id: "A",
    wide: true,
    icon: "📄",
    title: "Any document type",
    description: "PDF, Word, PowerPoint, Excel, or paste a URL. Whatever format your knowledge lives in.",
    badge: "PDF · DOCX · PPTX · XLSX · URL",
    gradient: true,
    code: false,
  },
  {
    id: "B",
    wide: false,
    icon: "🔍",
    title: "Source citations",
    description: "Every answer shows exactly which page it came from. Verify in seconds.",
    gradient: false,
    badge: "",
    code: false,
  },
  {
    id: "C",
    wide: false,
    icon: "📊",
    title: "Confidence scoring",
    description: "High / Medium / Low badge on every answer. Know when to dig deeper.",
    gradient: false,
    badge: "",
    code: false,
  },
  {
    id: "D",
    wide: false,
    icon: "⚡",
    title: "Embeddable widget",
    description: "Drop a script tag on any website. Instant AI chatbot powered by your docs.",
    code: true,
    gradient: false,
    badge: "",
  },
  {
    id: "E",
    wide: false,
    icon: "🔌",
    title: "API access",
    description: "Query your knowledge base from any app. Build Slack bots, internal tools, automations.",
    gradient: false,
    badge: "",
    code: false,
  },
  {
    id: "F",
    wide: true,
    icon: "📁",
    title: "Workspaces",
    description: "Organise documents by project or department. Chat scoped to exactly what's relevant.",
    gradient: false,
    badge: "",
    code: false,
  },
];

export default function BentoFeatures() {
  return (
    <section className="px-6 md:px-16 py-24 bg-slate-50" id="features">
      <motion.div
        variants={staggerContainer}
        initial="hidden"
        whileInView="visible"
        viewport={{ once: true, margin: "-80px" }}
        className="max-w-5xl mx-auto"
      >
        <motion.p variants={fadeUp} className="text-center text-xs font-bold uppercase tracking-widest text-blue-500 mb-3">
          Features
        </motion.p>
        <motion.h2 variants={fadeUp} className="text-center text-4xl md:text-5xl font-black text-slate-900 mb-4 tracking-tight">
          Everything you need.{" "}
          <span className="bg-gradient-to-r from-blue-600 to-cyan-400 bg-clip-text text-transparent">
            Nothing you don&apos;t.
          </span>
        </motion.h2>
        <motion.p variants={fadeUp} className="text-center text-slate-500 mb-16 max-w-lg mx-auto">
          Built lean and fast. Every feature solves a real problem.
        </motion.p>

        <motion.div variants={staggerContainer} className="grid grid-cols-1 md:grid-cols-3 gap-4">
          {FEATURES.map((f) => (
            <motion.div
              key={f.id}
              variants={fadeUp}
              whileHover={{ y: -6, boxShadow: "0 20px 40px rgba(37,99,235,0.10)" }}
              className={`${f.wide ? "md:col-span-2" : "col-span-1"} ${
                f.gradient
                  ? "bg-gradient-to-br from-blue-50 to-cyan-50 border-blue-100"
                  : "bg-white border-slate-100"
              } border rounded-2xl p-7 cursor-default transition-shadow`}
            >
              <motion.span
                whileHover={{ rotate: [0, -10, 10, 0] }}
                transition={{ duration: 0.4 }}
                className="text-3xl block mb-4"
              >
                {f.icon}
              </motion.span>
              <h3 className="font-bold text-slate-900 text-lg mb-2">{f.title}</h3>
              <p className="text-sm text-slate-500 leading-relaxed">{f.description}</p>
              {f.badge && (
                <div className="mt-4 flex flex-wrap gap-2">
                  {f.badge.split(" · ").map((b) => (
                    <span key={b} className="text-xs px-2 py-0.5 rounded-full bg-white border border-blue-100 text-blue-600 font-medium">
                      {b}
                    </span>
                  ))}
                </div>
              )}
              {f.code && (
                <pre className="mt-4 bg-slate-900 text-green-400 text-xs rounded-lg p-3 overflow-hidden font-mono">
                  {`<script\n  data-token="…"\n  src="widget.js">\n</script>`}
                </pre>
              )}
            </motion.div>
          ))}
        </motion.div>
      </motion.div>
    </section>
  );
}
