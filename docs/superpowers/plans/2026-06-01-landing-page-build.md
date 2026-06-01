# Landing Page Build Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the fully-animated AskMyDocs landing page with 9 sections and Framer Motion scroll/hover animations.

**Architecture:** Each section is its own component under `frontend/components/landing/`. A shared `frontend/lib/animations.ts` holds all Framer Motion variant definitions so no component duplicates them. The root `page.tsx` is a thin orchestrator that imports and renders all sections.

**Tech Stack:** Next.js 14 App Router, TypeScript, Tailwind CSS, Framer Motion

---

## File Map

| Action | File | Responsibility |
|--------|------|----------------|
| Modify | `frontend/package.json` | Add framer-motion |
| Create | `frontend/lib/animations.ts` | Shared Framer Motion variants |
| Modify | `frontend/app/globals.css` | Dot-grid pattern + marquee keyframe |
| Create | `frontend/components/landing/Hero.tsx` | Hero with floating mockup |
| Create | `frontend/components/landing/TechBar.tsx` | Powered-by logo strip |
| Create | `frontend/components/landing/BentoFeatures.tsx` | 6-card feature grid |
| Create | `frontend/components/landing/HowItWorks.tsx` | 4-step stepper |
| Create | `frontend/components/landing/EmbedSpotlight.tsx` | Dark B2B embed section |
| Create | `frontend/components/landing/ShareSpotlight.tsx` | Public sharing section |
| Create | `frontend/components/landing/UseCases.tsx` | 4 persona cards |
| Create | `frontend/components/landing/FinalCTA.tsx` | Dark conversion section |
| Create | `frontend/components/landing/LandingFooter.tsx` | 3-col footer |
| Replace | `frontend/app/page.tsx` | Thin orchestrator |

---

## Task 1: Install Framer Motion + shared animation variants + globals

**Files:**
- Modify: `frontend/package.json`
- Create: `frontend/lib/animations.ts`
- Modify: `frontend/app/globals.css`

- [ ] **Step 1: Install framer-motion**

```bash
cd /Users/anilpujari/Desktop/Work/zoniqx/testrepo/rag-app/frontend && npm install framer-motion
```

Expected: `added 1 package` (or similar). No errors.

- [ ] **Step 2: Create `frontend/lib/animations.ts`**

```typescript
import type { Variants } from "framer-motion";

export const fadeUp: Variants = {
  hidden: { opacity: 0, y: 40 },
  visible: { opacity: 1, y: 0, transition: { duration: 0.6, ease: "easeOut" } },
};

export const fadeIn: Variants = {
  hidden: { opacity: 0 },
  visible: { opacity: 1, transition: { duration: 0.5 } },
};

export const slideLeft: Variants = {
  hidden: { opacity: 0, x: -60 },
  visible: { opacity: 1, x: 0, transition: { duration: 0.7, ease: "easeOut" } },
};

export const slideRight: Variants = {
  hidden: { opacity: 0, x: 60 },
  visible: { opacity: 1, x: 0, transition: { duration: 0.7, ease: "easeOut" } },
};

export const staggerContainer: Variants = {
  hidden: {},
  visible: { transition: { staggerChildren: 0.12 } },
};

export const scaleIn: Variants = {
  hidden: { opacity: 0, scale: 0.8 },
  visible: {
    opacity: 1,
    scale: 1,
    transition: { type: "spring", stiffness: 100 },
  },
};
```

- [ ] **Step 3: Add dot-grid pattern and marquee keyframe to `frontend/app/globals.css`**

Append to the end of the existing file:

```css
/* Dot grid background pattern */
.dot-grid {
  background-image: radial-gradient(circle, #cbd5e1 1px, transparent 1px);
  background-size: 24px 24px;
}

/* Infinite horizontal marquee for TechBar */
@keyframes marquee {
  from { transform: translateX(0); }
  to   { transform: translateX(-50%); }
}
.animate-marquee {
  animation: marquee 20s linear infinite;
}
```

- [ ] **Step 4: TypeScript check**

```bash
cd /Users/anilpujari/Desktop/Work/zoniqx/testrepo/rag-app/frontend && npx tsc --noEmit 2>&1 | head -10
```

Expected: no output (no errors).

---

## Task 2: Hero

**Files:**
- Create: `frontend/components/landing/Hero.tsx`

- [ ] **Step 1: Create `frontend/components/landing/Hero.tsx`**

```tsx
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
            {/* Main card */}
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

              {/* Source citation badges */}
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

            {/* Floating badge — top left */}
            <motion.div
              initial={{ opacity: 0, scale: 0.8, x: -10 }}
              animate={{ opacity: 1, scale: 1, x: 0 }}
              transition={{ delay: 1, type: "spring", stiffness: 120 }}
              className="absolute -top-4 -left-4 bg-white rounded-xl shadow-lg border border-slate-100 px-3 py-2 flex items-center gap-2"
            >
              <span className="text-green-500 text-sm">✓</span>
              <span className="text-xs font-semibold text-slate-700">3 docs indexed</span>
            </motion.div>

            {/* Floating badge — bottom right */}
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
```

- [ ] **Step 2: TypeScript check**

```bash
cd /Users/anilpujari/Desktop/Work/zoniqx/testrepo/rag-app/frontend && npx tsc --noEmit 2>&1 | head -10
```

Expected: no errors.

---

## Task 3: TechBar

**Files:**
- Create: `frontend/components/landing/TechBar.tsx`

- [ ] **Step 1: Create `frontend/components/landing/TechBar.tsx`**

```tsx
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
```

- [ ] **Step 2: TypeScript check**

```bash
cd /Users/anilpujari/Desktop/Work/zoniqx/testrepo/rag-app/frontend && npx tsc --noEmit 2>&1 | head -10
```

Expected: no errors.

---

## Task 4: BentoFeatures

**Files:**
- Create: `frontend/components/landing/BentoFeatures.tsx`

- [ ] **Step 1: Create `frontend/components/landing/BentoFeatures.tsx`**

```tsx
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
  },
  {
    id: "B",
    wide: false,
    icon: "🔍",
    title: "Source citations",
    description: "Every answer shows exactly which page it came from. Verify in seconds.",
    gradient: false,
  },
  {
    id: "C",
    wide: false,
    icon: "📊",
    title: "Confidence scoring",
    description: "High / Medium / Low badge on every answer. Know when to dig deeper.",
    gradient: false,
  },
  {
    id: "D",
    wide: false,
    icon: "⚡",
    title: "Embeddable widget",
    description: "Drop a script tag on any website. Instant AI chatbot powered by your docs.",
    code: true,
    gradient: false,
  },
  {
    id: "E",
    wide: false,
    icon: "🔌",
    title: "API access",
    description: "Query your knowledge base from any app. Build Slack bots, internal tools, automations.",
    gradient: false,
  },
  {
    id: "F",
    wide: true,
    icon: "📁",
    title: "Workspaces",
    description: "Organise documents by project or department. Chat scoped to exactly what's relevant.",
    gradient: false,
  },
] as const;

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
              {"badge" in f && f.badge && (
                <div className="mt-4 flex flex-wrap gap-2">
                  {f.badge.split(" · ").map((b) => (
                    <span key={b} className="text-xs px-2 py-0.5 rounded-full bg-white border border-blue-100 text-blue-600 font-medium">
                      {b}
                    </span>
                  ))}
                </div>
              )}
              {"code" in f && f.code && (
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
```

- [ ] **Step 2: TypeScript check**

```bash
cd /Users/anilpujari/Desktop/Work/zoniqx/testrepo/rag-app/frontend && npx tsc --noEmit 2>&1 | head -10
```

Expected: no errors.

---

## Task 5: HowItWorks

**Files:**
- Create: `frontend/components/landing/HowItWorks.tsx`

- [ ] **Step 1: Create `frontend/components/landing/HowItWorks.tsx`**

```tsx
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

          {STEPS.map((step, i) => (
            <motion.div
              key={step.n}
              variants={fadeUp}
              custom={i}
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
```

- [ ] **Step 2: TypeScript check**

```bash
cd /Users/anilpujari/Desktop/Work/zoniqx/testrepo/rag-app/frontend && npx tsc --noEmit 2>&1 | head -10
```

Expected: no errors.

---

## Task 6: EmbedSpotlight

**Files:**
- Create: `frontend/components/landing/EmbedSpotlight.tsx`

- [ ] **Step 1: Create `frontend/components/landing/EmbedSpotlight.tsx`**

```tsx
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
            {/* Fake browser chrome */}
            <div className="flex items-center gap-2 mb-4">
              <div className="w-3 h-3 rounded-full bg-red-500/60" />
              <div className="w-3 h-3 rounded-full bg-yellow-500/60" />
              <div className="w-3 h-3 rounded-full bg-green-500/60" />
              <div className="flex-1 h-5 rounded bg-slate-700 ml-2" />
            </div>
            {/* Fake page content */}
            <div className="space-y-2 mb-4">
              <div className="h-4 bg-slate-700 rounded w-3/4" />
              <div className="h-3 bg-slate-700/60 rounded w-full" />
              <div className="h-3 bg-slate-700/60 rounded w-5/6" />
              <div className="h-3 bg-slate-700/60 rounded w-4/5" />
            </div>
            {/* Chat widget bubble */}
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
```

- [ ] **Step 2: TypeScript check**

```bash
cd /Users/anilpujari/Desktop/Work/zoniqx/testrepo/rag-app/frontend && npx tsc --noEmit 2>&1 | head -10
```

Expected: no errors.

---

## Task 7: ShareSpotlight

**Files:**
- Create: `frontend/components/landing/ShareSpotlight.tsx`

- [ ] **Step 1: Create `frontend/components/landing/ShareSpotlight.tsx`**

```tsx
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
              <span className="ml-auto text-xs text-slate-400 bg-slate-800 px-2 py-0.5 rounded-full">
                Read-only
              </span>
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
```

- [ ] **Step 2: TypeScript check**

```bash
cd /Users/anilpujari/Desktop/Work/zoniqx/testrepo/rag-app/frontend && npx tsc --noEmit 2>&1 | head -10
```

Expected: no errors.

---

## Task 8: UseCases

**Files:**
- Create: `frontend/components/landing/UseCases.tsx`

- [ ] **Step 1: Create `frontend/components/landing/UseCases.tsx`**

```tsx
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
```

- [ ] **Step 2: TypeScript check**

```bash
cd /Users/anilpujari/Desktop/Work/zoniqx/testrepo/rag-app/frontend && npx tsc --noEmit 2>&1 | head -10
```

Expected: no errors.

---

## Task 9: FinalCTA

**Files:**
- Create: `frontend/components/landing/FinalCTA.tsx`

- [ ] **Step 1: Create `frontend/components/landing/FinalCTA.tsx`**

```tsx
"use client";

import { motion } from "framer-motion";
import { fadeUp, staggerContainer } from "@/lib/animations";
import Link from "next/link";

export default function FinalCTA() {
  return (
    <section className="px-6 md:px-16 py-24 bg-slate-900 overflow-hidden relative">
      {/* Animated background orbs */}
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
```

- [ ] **Step 2: TypeScript check**

```bash
cd /Users/anilpujari/Desktop/Work/zoniqx/testrepo/rag-app/frontend && npx tsc --noEmit 2>&1 | head -10
```

Expected: no errors.

---

## Task 10: LandingFooter

**Files:**
- Create: `frontend/components/landing/LandingFooter.tsx`

- [ ] **Step 1: Create `frontend/components/landing/LandingFooter.tsx`**

```tsx
import Link from "next/link";

const PRODUCT_LINKS = ["Features", "How it Works", "Use Cases", "Sign Up"];
const BUSINESS_LINKS = ["Embed Widget", "API Access", "Workspaces", "Share Links"];

export default function LandingFooter() {
  return (
    <footer className="bg-slate-950 border-t border-slate-800 px-6 md:px-16 py-12">
      <div className="max-w-6xl mx-auto grid grid-cols-1 md:grid-cols-3 gap-10">
        {/* Brand */}
        <div>
          <div className="text-xl font-black bg-gradient-to-r from-blue-400 to-cyan-400 bg-clip-text text-transparent mb-3">
            📝 AskMyDocs
          </div>
          <p className="text-sm text-slate-500 leading-relaxed mb-4">
            Chat with your documents, powered by AI.
          </p>
          <p className="text-xs text-slate-600">© 2026 AskMyDocs. All rights reserved.</p>
        </div>

        {/* Product links */}
        <div>
          <div className="text-xs font-bold uppercase tracking-widest text-slate-500 mb-4">Product</div>
          <ul className="space-y-2">
            {PRODUCT_LINKS.map((l) => (
              <li key={l}>
                <Link href="/login" className="text-sm text-slate-400 hover:text-white transition-colors">
                  {l}
                </Link>
              </li>
            ))}
          </ul>
        </div>

        {/* Business links */}
        <div>
          <div className="text-xs font-bold uppercase tracking-widest text-slate-500 mb-4">For Business</div>
          <ul className="space-y-2">
            {BUSINESS_LINKS.map((l) => (
              <li key={l}>
                <Link href="/login" className="text-sm text-slate-400 hover:text-white transition-colors">
                  {l}
                </Link>
              </li>
            ))}
          </ul>
          <div className="mt-6 text-xs text-slate-600">
            Built with Groq · LangChain · FastAPI · Next.js
          </div>
        </div>
      </div>
    </footer>
  );
}
```

- [ ] **Step 2: TypeScript check**

```bash
cd /Users/anilpujari/Desktop/Work/zoniqx/testrepo/rag-app/frontend && npx tsc --noEmit 2>&1 | head -10
```

Expected: no errors.

---

## Task 11: Wire up page.tsx + final build check

**Files:**
- Replace: `frontend/app/page.tsx`

- [ ] **Step 1: Replace `frontend/app/page.tsx`**

```tsx
import Hero from "@/components/landing/Hero";
import TechBar from "@/components/landing/TechBar";
import BentoFeatures from "@/components/landing/BentoFeatures";
import HowItWorks from "@/components/landing/HowItWorks";
import EmbedSpotlight from "@/components/landing/EmbedSpotlight";
import ShareSpotlight from "@/components/landing/ShareSpotlight";
import UseCases from "@/components/landing/UseCases";
import FinalCTA from "@/components/landing/FinalCTA";
import LandingFooter from "@/components/landing/LandingFooter";

export default function Home() {
  return (
    <main>
      <Hero />
      <TechBar />
      <BentoFeatures />
      <HowItWorks />
      <EmbedSpotlight />
      <ShareSpotlight />
      <UseCases />
      <FinalCTA />
      <LandingFooter />
    </main>
  );
}
```

- [ ] **Step 2: Full TypeScript check**

```bash
cd /Users/anilpujari/Desktop/Work/zoniqx/testrepo/rag-app/frontend && npx tsc --noEmit 2>&1
```

Expected: no output (zero errors).

- [ ] **Step 3: Production build check**

```bash
cd /Users/anilpujari/Desktop/Work/zoniqx/testrepo/rag-app/frontend && npm run build 2>&1 | tail -20
```

Expected: build succeeds, Route table shows `/` with all sections.

---

## Self-Review

**Spec coverage:**
- [x] Navbar — already exists in `Navbar.tsx`, not rebuilt (it wraps the page via layout)
- [x] Hero with floating mockup + source citation badges — Task 2
- [x] TechBar with marquee — Task 3
- [x] Bento grid with 6 feature cards (F-01, F-03, F-05, F-06, F-07, F-09) — Task 4
- [x] HowItWorks 4-step stepper with animated connector line — Task 5
- [x] EmbedSpotlight dark section — Task 6
- [x] ShareSpotlight — Task 7
- [x] UseCases 4 personas with feature chips — Task 8
- [x] FinalCTA with glow pulse animation — Task 9
- [x] LandingFooter — Task 10
- [x] Framer Motion: `fadeUp`, `staggerContainer`, `slideLeft`, `slideRight`, `scaleIn` all defined in `animations.ts`
- [x] `whileInView` on all scroll-triggered sections
- [x] Continuous float on hero mockup
- [x] Glow pulse on CTA button
- [x] Background orb pulse on FinalCTA
- [x] `animate-marquee` CSS class in globals.css
- [x] Dot-grid pattern in globals.css

**Placeholder scan:** No TBDs. All components have complete code.

**Type consistency:**
- All components import variants from `@/lib/animations` — no local redefinitions
- All `motion.div` usage is with valid Framer Motion props
- No `any` types
