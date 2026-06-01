"use client";

import { motion } from "framer-motion";
import { fadeUp, staggerContainer, scaleIn } from "@/lib/animations";

const STEPS = [
  { n: "1", icon: "📤", title: "Upload your documents", body: "PDF, Word, PowerPoint, Excel, or a URL. Drop one file or fifty — any text-based format works." },
  { n: "2", icon: "🧠", title: "AI indexes and understands", body: "Your documents are chunked, embedded, and stored in your private vector store. You get an instant summary of each file." },
  { n: "3", icon: "💬", title: "Ask in plain language", body: "Chat naturally. AskMyDocs retrieves only relevant context, answers concisely, and cites the exact page." },
  { n: "4", icon: "🔗", title: "Share or embed", body: "Share a public link for read-only access, or embed the chat widget on your own website with one line of code." },
];

export default function HowItWorks() {
  return (
    <section className="px-6 md:px-16 py-24 bg-white" id="how-it-works">
      <motion.div
        variants={staggerContainer}
        initial="hidden"
        whileInView="visible"
        viewport={{ once: true, margin: "-80px" }}
        className="max-w-5xl mx-auto"
      >
        <motion.p variants={fadeUp} className="text-center text-xs font-bold uppercase tracking-widest text-cyan-500 mb-3">
          How It Works
        </motion.p>
        <motion.h2 variants={fadeUp} className="text-center text-4xl md:text-5xl font-black text-slate-900 mb-4 tracking-tight">
          Up and running in{" "}
          <span className="bg-gradient-to-r from-blue-600 to-cyan-400 bg-clip-text text-transparent">
            minutes.
          </span>
        </motion.h2>
        <motion.p variants={fadeUp} className="text-center text-slate-500 mb-20 max-w-lg mx-auto">
          No setup, no complexity. Just upload, index, and ask.
        </motion.p>

        <motion.div variants={staggerContainer} className="grid grid-cols-1 md:grid-cols-4 gap-6 relative">
          {/* Animated connector line — desktop only */}
          <div className="hidden md:block absolute top-8 left-[12.5%] right-[12.5%] h-px overflow-hidden">
            <motion.div
              initial={{ scaleX: 0 }}
              whileInView={{ scaleX: 1 }}
              viewport={{ once: true }}
              transition={{ duration: 1.2, ease: "easeInOut", delay: 0.4 }}
              className="h-full origin-left"
              style={{ borderTop: "2px dashed #bfdbfe" }}
            />
          </div>

          {STEPS.map((step) => (
            <motion.div
              key={step.n}
              variants={fadeUp}
              className="flex flex-col items-center text-center"
            >
              <motion.div
                variants={scaleIn}
                className="w-16 h-16 rounded-2xl bg-gradient-to-br from-blue-600 to-cyan-400 flex items-center justify-center text-2xl mb-4 shadow-lg shadow-blue-200 relative z-10"
              >
                {step.icon}
              </motion.div>
              <div className="text-xs font-bold text-blue-400 mb-2">Step {step.n}</div>
              <h3 className="font-bold text-slate-900 mb-2">{step.title}</h3>
              <p className="text-sm text-slate-500 leading-relaxed">{step.body}</p>
            </motion.div>
          ))}
        </motion.div>
      </motion.div>
    </section>
  );
}
