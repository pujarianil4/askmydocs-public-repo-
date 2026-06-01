# AskMyDocs — Landing Page Redesign Spec (v2)

**Goal:** Replace the current basic 3-section landing page with a modern, conversion-focused design that communicates real product value — grounded in the feature roadmap.

**Updated from v1:** Bento grid, how it works, and use cases now reflect the actual feature set from the feature roadmap. Added Embed Widget Spotlight section as the primary B2B callout.

---

## Section Plan (top → bottom)

| # | Section | Purpose | Key Feature Referenced |
|---|---------|---------|----------------------|
| 1 | Navbar | Navigation + CTA, always visible | — |
| 2 | Hero | First impression, primary conversion | All |
| 3 | Trusted By / Tech Bar | Build credibility | — |
| 4 | Features Bento Grid | Show the product depth | F-01, F-03, F-05, F-06, F-07, F-09 |
| 5 | How It Works | Reduce friction, explain the flow | F-02, F-03 |
| 6 | **Embed Widget Spotlight** | B2B conversion — biggest business hook | F-07 |
| 7 | Share Feature Spotlight | Public sharing differentiator | F-11 |
| 8 | Use Cases | Speak to different user types | F-01, F-05, F-06, F-07, F-09 |
| 9 | Final CTA | Last conversion push | — |
| 10 | Footer | Links, credits, legal | — |

---

## Section Details

### 1. Navbar
- Sticky with glassmorphism (`backdrop-blur`, semi-transparent white)
- Left: `📝 AskMyDocs` logo with gradient text
- Center: anchor links — Features · How it Works · For Business · Use Cases
- Right: Login (outline) + Get Started (gradient fill)
- On scroll: thin shadow appears
- Mobile: hamburger menu

---

### 2. Hero
The most important section. Must communicate value in under 5 seconds.

**Layout:** Two-column on desktop, stacked on mobile

**Left column — text:**
- Pill badge: `✦ AI-Powered Document Intelligence`
- Headline: `Your documents,`  
  `finally answerable.`  
  *(large, bold, two lines)*
- Subtext: `Upload any document. Ask questions in plain language. Get cited, confident answers — then share your knowledge base with anyone.`
- CTA row:
  - `Start for free →` (gradient fill)
  - `See how it works` (ghost / scroll anchor)
- Trust line: `No credit card · PDF, Word, PowerPoint & more · Instant answers`

**Right column — floating UI mockup:**
- Realistic chat UI card showing:
  - A question: *"What are the key risks in section 4?"*
  - A short AI answer (2 sentences)
  - Source citation badges below: `📄 report.pdf · p.12`  `📄 report.pdf · p.34`
- Floating animation (`@keyframes float`, gentle 6s loop)
- Glow shadow behind the card
- Small floating badge top-left of card: `✓ 3 documents indexed`
- Small floating badge bottom-right: `Source cited · Page 12`

**Background:** Layered radial gradients + subtle dot-grid pattern

---

### 3. Trusted By / Tech Bar
Thin horizontal band. Muted, confidence-building.

- Label: `Powered by`
- Items: `Groq` · `LangChain` · `ChromaDB` · `HuggingFace` · `FastAPI` · `Next.js`
- Grayscale, ~40% opacity — not distracting
- Slow horizontal marquee scroll on mobile

---

### 4. Features Bento Grid
Modern asymmetric bento layout. Each card maps to a real roadmap feature.

**Grid layout (desktop): 3 columns, 2 rows**

| Card | Size | Feature | Roadmap | Description |
|------|------|---------|---------|-------------|
| A | 2×1 (wide) | **Any document type** | F-03 | PDF, Word, PowerPoint, Excel, or paste a URL. Whatever format your knowledge lives in. |
| B | 1×1 | **Source citations** | F-01 | Every answer shows exactly which page it came from. Verify in seconds. |
| C | 1×1 | **Confidence scoring** | F-05 | High / Medium / Low confidence badge on every answer. Know when to dig deeper. |
| D | 1×1 | **Embeddable widget** | F-07 | Drop a `<script>` tag on any website. Instant AI chatbot powered by your docs. |
| E | 1×1 | **API access** | F-09 | Query your knowledge base from any app. Build Slack bots, internal tools, automations. |
| F | 2×1 (wide) | **Workspaces** | F-06 | Organise documents by project or department. Chat scoped to exactly what's relevant. |

**Card design:**
- White background, `border border-slate-100`, `rounded-2xl`
- Each card: icon (large, top-left) + bold title + 1-line description
- Card A (Any doc type): light blue gradient tint background, shows file type icons (PDF, DOCX, PPTX, XLSX, 🌐)
- Card D (Embed): shows a tiny code snippet `<script data-token="...">` as a visual
- Card F (Workspaces): shows 3 mini folder tabs stacked
- Hover: `-translate-y-1 shadow-md transition`

---

### 5. How It Works
Updated to reflect multiple file types and auto-summary.

**Layout:** Horizontal stepper on desktop, vertical on mobile. Dashed line connecting steps.

| Step | Icon | Title | Description |
|------|------|-------|-------------|
| 1 | 📤 | Upload your documents | PDF, Word, PowerPoint, Excel, or a URL. Drop one file or fifty — any text-based format works. |
| 2 | 🧠 | AI indexes and understands | Your documents are chunked, embedded, and stored in your private vector store. You get an instant auto-summary of each file. |
| 3 | 💬 | Ask in plain language | Chat naturally. AskMyDocs retrieves only the relevant context, answers concisely, and cites the exact page. |
| 4 | 🔗 | Share or embed | Share a public link for read-only access, or embed the chat widget on your own website with one line of code. |

*4 steps instead of 3 — step 4 introduces sharing and embedding as a natural final step.*

**Design:**
- Numbered gradient circles
- Dashed connector line between circles
- Each step: icon above number, bold title, body text
- Alternating card background (`white` / `slate-50`) on mobile stacked view

---

### 6. Embed Widget Spotlight *(new — B2B hook)*
Dedicated section for the highest-ROI business feature. Targets decision-makers.

**Layout:** Split — left text, right visual. Dark background (`slate-900`) for high contrast.

**Left — text:**
- Label pill: `FOR BUSINESSES`
- Headline: `Add an AI chatbot to your website.`  
  `One line of code.`
- Body: `Upload your product docs, FAQs, or support manuals. Paste a script tag. Your customers get instant answers — without opening a support ticket.`
- Sub-bullets:
  - `✓ No coding required beyond the script tag`
  - `✓ Always answers from your documents — not the open internet`
  - `✓ Works on any website, any stack`
- CTA: `Get your embed code →` (white button on dark bg)

**Right — visual:**
- Code block (dark, syntax highlighted):
  ```html
  <script
    src="https://askmydocs.com/widget.js"
    data-token="your-token-here">
  </script>
  ```
- Arrow pointing right →
- Mockup of a website (simple wireframe) with the AskMyDocs chat bubble in the bottom-right corner
- The chat bubble is open showing one question + answer

**Background:** `slate-900` dark section — visually separates it from the rest of the page.

---

### 7. Share Feature Spotlight
The personal/individual sharing story — counterpart to the embed spotlight.

**Layout:** Split — right is text, left is visual. Light blue-tinted background.

**Left — visual:**
- Mockup of the shared chat page showing:
  - The owner card: avatar circle with first letter + `Shared by anil@company.com` + `Read-only` badge
  - A chat message exchange below it
- Optional: small lock icon badge with label `Password protect available`

**Right — text:**
- Label pill: `PUBLIC SHARING`
- Headline: `Share your knowledge base — publicly.`
- Body: `Every account gets a unique share link. Send it to a client, a colleague, or the world. They chat with your documents — you stay in control.`
- Sub-bullets:
  - `✓ No login needed for the recipient`
  - `✓ Read-only — they can ask, not upload`
  - `✓ Optional password protection`
- CTA: `Create your share link →`

---

### 8. Use Cases
4 persona cards — each references specific features that help them.

**Layout:** 2×2 grid on desktop, vertical stack on mobile. Top-border accent colour per persona.

| Persona | Accent | Headline | Body | Features highlighted |
|---------|--------|---------|------|---------------------|
| 📖 Researchers | `blue` | Read smarter, not longer | Upload papers and reports. Ask for methodology, pull quotes, compare findings. Every answer shows the exact page. | F-01 source citations, F-03 multiple formats |
| 🏢 Businesses | `indigo` | Deploy a support bot in minutes | Upload your docs, embed the widget, go live. Customers get answers. Your team gets fewer tickets. | F-07 embed widget, F-09 API, F-06 workspaces |
| ⚖️ Legal & Finance | `violet` | Find the clause. Verify the source. | Ask contracts, filings, and reports precise questions. Confidence scores tell you when to double-check. | F-01 citations, F-05 confidence, F-11 password links |
| 🎓 Students | `cyan` | Study with a tutor that never gets tired | Upload textbooks, lecture notes, research papers. Ask questions naturally. The chat remembers what you've discussed. | F-02 auto summary, conversation memory |

**Card design:**
- White card, `rounded-2xl`, `border-t-4` in the accent colour
- Persona emoji (large) + bold headline + body text + feature tags at bottom as small chips

---

### 9. Final CTA Section
High contrast. Drives sign-up.

**Background:** Deep dark gradient (`from-slate-900 to-blue-950`)
**Headline:** `Start talking to your documents today.`
**Subtext:** `Free to use. Any document format. Your data stays yours.`
**CTA:** `Create your account →` (large, white button with blue text)
**Secondary:** `Already have an account? Sign in`
**Below CTAs (trust line):** `No credit card · Setup in 30 seconds · Cancel anytime`

---

### 10. Footer
Clean, 3-column.

**Left:** Logo + `Chat with your documents, powered by AI.` + `© 2026 AskMyDocs`
**Center:**
- Product: Features · How it Works · Use Cases
- Account: Sign Up · Login
**Right:**
- For Business: Embed Widget · API Access · Workspaces
- Built with: Groq · LangChain · FastAPI · Next.js

---

## Design Language

| Token | Value |
|-------|-------|
| Primary gradient | `from-blue-600 to-cyan-400` |
| Dark accent | `#0f172a` (slate-900) |
| Background | `#f8fafc` (slate-50) |
| Dark section bg | `#0f172a` (Embed spotlight, Final CTA) |
| Card background | `#ffffff` with `border-slate-100` |
| Body text | `text-slate-600` |
| Headline | `text-slate-900 font-black` |
| Border radius | `rounded-2xl` cards, `rounded-full` badges/pills |
| Shadow | `shadow-sm` default, `shadow-xl` hero mockup |
| Font | Inter (already loaded) |

**Modern touches:**
- Layered `radial-gradient` mesh on hero background
- Subtle dot-grid CSS pattern on hero
- `backdrop-blur` glassmorphism navbar
- Framer Motion scroll + hover animations throughout (see Animation Plan below)
- Dark `slate-900` embed section breaks the light page rhythm — creates visual drama
- Section alternation: `white` → `slate-50` → `white` → `slate-900` (embed) → `slate-50` → `slate-900` (CTA)

---

## Animation Plan (Framer Motion)

### Install
```bash
npm install framer-motion
```

### Core patterns used throughout

```typescript
// 1. Fade-up on scroll — used on almost every element
const fadeUp = {
  hidden: { opacity: 0, y: 40 },
  visible: { opacity: 1, y: 0, transition: { duration: 0.6, ease: "easeOut" } },
};

// 2. Stagger container — wraps lists/grids to animate children one by one
const staggerContainer = {
  hidden: {},
  visible: { transition: { staggerChildren: 0.12 } },
};

// 3. Slide in from side — used for spotlight split sections
const slideLeft  = { hidden: { opacity: 0, x: -60 }, visible: { opacity: 1, x: 0, transition: { duration: 0.7, ease: "easeOut" } } };
const slideRight = { hidden: { opacity: 0, x:  60 }, visible: { opacity: 1, x: 0, transition: { duration: 0.7, ease: "easeOut" } } };

// 4. All scroll triggers use:
<motion.div variants={fadeUp} initial="hidden" whileInView="visible" viewport={{ once: true, margin: "-80px" }}>
```

---

### Per-section animation breakdown

#### Hero
| Element | Animation | Details |
|---------|-----------|---------|
| Badge pill | `fadeUp` | first element, no delay |
| Headline line 1 | `fadeUp` | delay 0.1s |
| Headline line 2 (gradient) | `fadeUp` | delay 0.2s |
| Subtext | `fadeUp` | delay 0.3s |
| CTA buttons | `fadeUp` + `stagger` | delay 0.4s, buttons stagger 0.1s apart |
| Trust line | `fadeUp` | delay 0.5s |
| UI mockup card | `slideRight` + spring | enters from right, spring bounce: `type: "spring", stiffness: 80` |
| Floating badges on mockup | `fadeUp` staggered | appear 0.3s after card lands |
| **Continuous:** mockup float | `animate={{ y: [0, -12, 0] }}` | `repeat: Infinity`, duration 6s, `ease: "easeInOut"` |
| Background gradient orbs | `animate={{ scale: [1, 1.1, 1], opacity: [0.4, 0.6, 0.4] }}` | slow 8s pulse loop |

#### Tech Bar
| Element | Animation |
|---------|-----------|
| Section fade in | `fadeUp` on scroll |
| Logo items | `staggerContainer` + `fadeUp` children, 0.08s stagger |
| **Continuous:** logos marquee | CSS `@keyframes marquee` (not FM — better perf for infinite scroll) |

#### Features Bento Grid
| Element | Animation |
|---------|-----------|
| Section label + headline | `fadeUp` stagger |
| Grid container | `staggerContainer` |
| Each card | `fadeUp` child variant, cards animate in left-to-right, top-to-bottom |
| Card hover | `whileHover={{ y: -6, boxShadow: "0 20px 40px rgba(37,99,235,0.12)" }}` |
| Card A (large) | slightly longer duration `0.8s` — feels heavier/more important |
| Icon inside each card | `whileHover={{ rotate: [0, -10, 10, 0] }}` — quick wiggle on hover |

#### How It Works
| Element | Animation |
|---------|-----------|
| Label + headline | `fadeUp` |
| Connector line (SVG) | `pathLength: 0 → 1` using `useInView` — line draws itself as section scrolls in |
| Each step | `staggerContainer` children, 0.15s stagger |
| Step number circle | `scale: 0 → 1` with spring bounce |
| Step icon | `fadeUp` after circle appears |
| Step text | `fadeUp` slight delay after icon |

```typescript
// SVG path draw animation
<motion.path
  d="M 50 0 L 50 100"  // connector line
  stroke="#cbd5e1"
  strokeWidth="2"
  strokeDasharray="4 4"
  initial={{ pathLength: 0 }}
  whileInView={{ pathLength: 1 }}
  transition={{ duration: 1.2, ease: "easeInOut" }}
  viewport={{ once: true }}
/>
```

#### Embed Spotlight (dark section)
| Element | Animation |
|---------|-----------|
| Label pill | `fadeUp` |
| Headline (2 lines) | `fadeUp` stagger, line 2 delays 0.15s |
| Body + bullet points | `staggerContainer` — bullets tick in one by one |
| Check mark icons | `scale: 0 → 1` spring per bullet |
| CTA button | `fadeUp`, then `whileHover={{ scale: 1.03 }}` |
| Code block | `slideRight`, appears after text |
| Arrow between code → mockup | `animate={{ x: [0, 8, 0] }}` subtle loop |
| Website mockup with widget | `slideRight`, slight delay after code block |
| Chat bubble in mockup | `scale: 0 → 1` spring, pops in last |

#### Share Spotlight
| Element | Animation |
|---------|-----------|
| Share mockup card | `slideLeft` — enters from left |
| Text content | `slideRight` — enters from right |
| Password lock badge | `fadeUp` + spring scale |
| CTA button | `fadeUp`, `whileHover={{ scale: 1.03 }}` |

#### Use Cases
| Element | Animation |
|---------|-----------|
| Label + headline | `fadeUp` |
| Card grid | `staggerContainer`, 0.15s stagger |
| Each card | `fadeUp` child, `whileHover={{ y: -4 }}` |
| Top accent border | `scaleX: 0 → 1` on card enter (draws left to right) |
| Feature chips at bottom | `staggerContainer` within card, tiny 0.06s stagger |

#### Final CTA
| Element | Animation |
|---------|-----------|
| Headline | `fadeUp` |
| Subtext | `fadeUp`, 0.1s delay |
| CTA button | `fadeUp` + `whileHover={{ scale: 1.05 }}` + subtle glow pulse |
| **Continuous:** button glow | `animate={{ boxShadow: ["0 0 0px ...", "0 0 30px ..."] }}` 2s loop |
| Trust line | `fadeUp`, last |

---

### Shared animation utilities

Create `frontend/lib/animations.ts`:
```typescript
export const fadeUp = {
  hidden: { opacity: 0, y: 40 },
  visible: { opacity: 1, y: 0, transition: { duration: 0.6, ease: "easeOut" } },
};

export const fadeIn = {
  hidden: { opacity: 0 },
  visible: { opacity: 1, transition: { duration: 0.5 } },
};

export const slideLeft = {
  hidden: { opacity: 0, x: -60 },
  visible: { opacity: 1, x: 0, transition: { duration: 0.7, ease: "easeOut" } },
};

export const slideRight = {
  hidden: { opacity: 0, x: 60 },
  visible: { opacity: 1, x: 0, transition: { duration: 0.7, ease: "easeOut" } },
};

export const staggerContainer = {
  hidden: {},
  visible: { transition: { staggerChildren: 0.12 } },
};

export const scaleIn = {
  hidden: { opacity: 0, scale: 0.8 },
  visible: { opacity: 1, scale: 1, transition: { type: "spring", stiffness: 100 } },
};
```

All components import from this file — no duplicated variant definitions.

---

## File Structure

```
frontend/
  app/
    page.tsx                          ← imports all sections, thin orchestrator
  components/
    landing/
      Hero.tsx                        ← hero + floating mockup + continuous float
      TechBar.tsx                     ← powered-by logos + CSS marquee
      BentoFeatures.tsx               ← 6-card bento with stagger + hover
      HowItWorks.tsx                  ← 4-step stepper + SVG path draw
      EmbedSpotlight.tsx              ← dark B2B section, slide-in split
      ShareSpotlight.tsx              ← sharing section, slide-in split
      UseCases.tsx                    ← 4 persona cards with stagger
      FinalCTA.tsx                    ← dark CTA with glow pulse
      LandingFooter.tsx               ← 3-col footer
  lib/
    animations.ts                     ← shared Framer Motion variants (NEW)
  app/
    globals.css                       ← dot-grid pattern, CSS marquee keyframes
```

---

## What Changed from v1

| v1 | v2 |
|----|-----|
| 6 generic feature cards | 6 cards each tied to a specific roadmap feature (F-01, F-03, F-05, F-06, F-07, F-09) |
| 3-step how it works | 4-step (adds sharing/embedding as step 4) |
| Share spotlight only | Both Embed Spotlight (B2B, dark) + Share Spotlight (individual, light) |
| Use cases: generic descriptions | Use cases: each lists the specific features that help that persona |
| Hero mockup: plain chat UI | Hero mockup: chat UI with source citation badges visible |
| No mention of file types | File types (PDF, DOCX, PPTX, XLSX, URL) prominent in hero trust line + bento card A |
| No API/developer angle | API access + embed code as explicit feature cards and persona use case |

---

## Out of Scope

- Dark mode toggle
- Real testimonials / user photos
- Pricing page / tier comparison
- Blog or changelog
