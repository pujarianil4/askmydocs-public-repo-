"use client";

import { motion } from "framer-motion";
import { fadeUp } from "@/lib/animations";

const TECH = ["Groq", "LangChain", "ChromaDB", "HuggingFace", "FastAPI", "Next.js"];

export default function TechBar() {
  return (
    <section className="border-y border-slate-100 py-8 overflow-hidden bg-white">
      <motion.p
        variants={fadeUp}
        initial="hidden"
        whileInView="visible"
        viewport={{ once: true }}
        className="text-center text-xs font-bold uppercase tracking-widest text-slate-400 mb-6"
      >
        Powered by
      </motion.p>
      <div className="flex animate-marquee whitespace-nowrap gap-16 select-none">
        {[...TECH, ...TECH].map((name, i) => (
          <span key={i} className="text-slate-300 font-bold text-lg tracking-wide flex-shrink-0">
            {name}
          </span>
        ))}
      </div>
    </section>
  );
}
