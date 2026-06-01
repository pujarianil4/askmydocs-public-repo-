"use client";

import { motion } from "framer-motion";
import { fadeUp, staggerContainer } from "@/lib/animations";
import Link from "next/link";

export default function FinalCTA() {
  return (
    <section className="px-6 md:px-16 py-24 bg-slate-900 overflow-hidden relative">
      <motion.div
        animate={{ scale: [1, 1.2, 1], opacity: [0.3, 0.5, 0.3] }}
        transition={{ duration: 8, repeat: Infinity, ease: "easeInOut" }}
        className="absolute top-0 left-1/4 w-96 h-96 rounded-full bg-blue-600/20 blur-3xl pointer-events-none"
      />
      <motion.div
        animate={{ scale: [1.2, 1, 1.2], opacity: [0.2, 0.4, 0.2] }}
        transition={{ duration: 8, repeat: Infinity, ease: "easeInOut", delay: 2 }}
        className="absolute bottom-0 right-1/4 w-96 h-96 rounded-full bg-cyan-400/20 blur-3xl pointer-events-none"
      />

      <motion.div
        variants={staggerContainer}
        initial="hidden"
        whileInView="visible"
        viewport={{ once: true, margin: "-80px" }}
        className="max-w-3xl mx-auto text-center relative z-10"
      >
        <motion.h2 variants={fadeUp} className="text-4xl md:text-6xl font-black text-white mb-5 tracking-tight leading-tight">
          Start talking to your<br />documents today.
        </motion.h2>
        <motion.p variants={fadeUp} className="text-slate-400 text-xl mb-10">
          Free to use. Any document format. Your data stays yours.
        </motion.p>
        <motion.div variants={fadeUp} className="flex flex-wrap gap-4 justify-center mb-8">
          <motion.div
            whileHover={{ scale: 1.04 }}
            animate={{
              boxShadow: [
                "0 0 0px rgba(37,99,235,0)",
                "0 0 40px rgba(37,99,235,0.5)",
                "0 0 0px rgba(37,99,235,0)",
              ],
            }}
            transition={{ duration: 2.5, repeat: Infinity, ease: "easeInOut" }}
          >
            <Link
              href="/login"
              className="inline-block px-10 py-5 rounded-xl bg-gradient-to-r from-blue-600 to-cyan-400 text-white font-black text-xl shadow-2xl"
            >
              Create your account →
            </Link>
          </motion.div>
          <Link
            href="/login"
            className="inline-block px-10 py-5 rounded-xl border-2 border-slate-700 text-slate-300 font-bold text-xl hover:border-slate-500 hover:text-white transition-all"
          >
            Sign in
          </Link>
        </motion.div>
        <motion.p variants={fadeUp} className="text-slate-600 text-sm">
          No credit card · Setup in 30 seconds · Cancel anytime
        </motion.p>
      </motion.div>
    </section>
  );
}
