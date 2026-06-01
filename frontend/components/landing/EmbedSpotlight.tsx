"use client";

import { motion } from "framer-motion";
import { fadeUp, staggerContainer, slideRight } from "@/lib/animations";
import Link from "next/link";

const BULLETS = [
  "No coding required beyond the script tag",
  "Always answers from your documents — not the open internet",
  "Works on any website, any stack",
];

export default function EmbedSpotlight() {
  return (
    <section className="bg-slate-900 px-6 md:px-16 py-24 overflow-hidden" id="for-business">
      <div className="max-w-6xl mx-auto grid grid-cols-1 lg:grid-cols-2 gap-16 items-center">
        {/* Left — text */}
        <motion.div
          variants={staggerContainer}
          initial="hidden"
          whileInView="visible"
          viewport={{ once: true, margin: "-80px" }}
        >
          <motion.span variants={fadeUp} className="inline-block px-3 py-1 rounded-full text-xs font-bold uppercase tracking-widest text-cyan-400 bg-cyan-400/10 border border-cyan-400/20 mb-6">
            For Businesses
          </motion.span>
          <motion.h2 variants={fadeUp} className="text-4xl md:text-5xl font-black text-white leading-tight mb-6 tracking-tight">
            Add an AI chatbot<br />
            <span className="bg-gradient-to-r from-blue-400 to-cyan-400 bg-clip-text text-transparent">
              to your website.
            </span>
            <br />One line of code.
          </motion.h2>
          <motion.p variants={fadeUp} className="text-slate-400 mb-8 leading-relaxed">
            Upload your product docs, FAQs, or support manuals. Paste a script tag. Your customers get instant answers — without opening a support ticket.
          </motion.p>

          <motion.ul variants={staggerContainer} className="space-y-3 mb-10">
            {BULLETS.map((b, i) => (
              <motion.li key={i} variants={fadeUp} className="flex items-start gap-3">
                <motion.span
                  initial={{ scale: 0 }}
                  whileInView={{ scale: 1 }}
                  viewport={{ once: true }}
                  transition={{ delay: 0.2 + i * 0.1, type: "spring", stiffness: 200 }}
                  className="mt-0.5 w-5 h-5 rounded-full bg-cyan-400/20 border border-cyan-400/40 flex items-center justify-center text-cyan-400 text-xs flex-shrink-0"
                >
                  ✓
                </motion.span>
                <span className="text-slate-300 text-sm">{b}</span>
              </motion.li>
            ))}
          </motion.ul>

          <motion.div variants={fadeUp}>
            <Link
              href="/login"
              className="inline-block px-8 py-4 rounded-xl bg-white text-slate-900 font-bold text-lg hover:bg-slate-100 transition hover:-translate-y-0.5"
            >
              Get your embed code →
            </Link>
          </motion.div>
        </motion.div>

        {/* Right — code block + website mockup */}
        <div className="space-y-5">
          <motion.div
            variants={slideRight}
            initial="hidden"
            whileInView="visible"
            viewport={{ once: true, margin: "-80px" }}
          >
            <pre className="bg-slate-800 border border-slate-700 rounded-2xl p-6 text-sm overflow-x-auto font-mono">
              <code>
                <span className="text-slate-500">{`<!-- Paste on any page -->`}</span>{"\n"}
                <span className="text-cyan-400">{"<script"}</span>{"\n"}
                {"  "}<span className="text-blue-400">{"src"}</span><span className="text-white">{"="}</span><span className="text-green-400">{'"https://askmydocs.com/widget.js"'}</span>{"\n"}
                {"  "}<span className="text-blue-400">{"data-token"}</span><span className="text-white">{"="}</span><span className="text-green-400">{'"your-token-here"'}</span>{"\n"}
                <span className="text-cyan-400">{"></script>"}</span>
              </code>
            </pre>
          </motion.div>

          <motion.div
            variants={slideRight}
            initial="hidden"
            whileInView="visible"
            viewport={{ once: true, margin: "-80px" }}
            transition={{ delay: 0.2 }}
            className="bg-slate-800 border border-slate-700 rounded-2xl p-5 relative"
          >
            <div className="flex items-center gap-2 mb-4">
              <div className="w-3 h-3 rounded-full bg-red-500/60" />
              <div className="w-3 h-3 rounded-full bg-yellow-500/60" />
              <div className="w-3 h-3 rounded-full bg-green-500/60" />
              <div className="flex-1 h-5 rounded bg-slate-700 ml-2" />
            </div>
            <div className="space-y-2 mb-4">
              <div className="h-4 bg-slate-700 rounded w-3/4" />
              <div className="h-3 bg-slate-700/60 rounded w-full" />
              <div className="h-3 bg-slate-700/60 rounded w-5/6" />
              <div className="h-3 bg-slate-700/60 rounded w-4/5" />
            </div>
            <motion.div
              initial={{ scale: 0, opacity: 0 }}
              whileInView={{ scale: 1, opacity: 1 }}
              viewport={{ once: true }}
              transition={{ delay: 0.7, type: "spring", stiffness: 150 }}
              className="absolute bottom-5 right-5"
            >
              <motion.div
                whileHover={{ scale: 1.1 }}
                className="w-12 h-12 rounded-full bg-gradient-to-br from-blue-600 to-cyan-400 flex items-center justify-center text-white text-xl shadow-lg shadow-blue-900/50 cursor-pointer"
              >
                💬
              </motion.div>
            </motion.div>
          </motion.div>
        </div>
      </div>
    </section>
  );
}
