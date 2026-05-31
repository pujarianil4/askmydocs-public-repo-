import Link from "next/link";

export default function Home() {
  return (
    <main>
      {/* Hero */}
      <section className="text-center px-16 py-28 relative overflow-hidden">
        <div className="absolute inset-0 -z-10 bg-[radial-gradient(ellipse_at_50%_0%,rgba(37,99,235,0.08),transparent_70%)]" />
        <span className="inline-block px-4 py-1.5 rounded-full text-xs font-bold uppercase tracking-widest text-blue-600 bg-blue-50 border border-blue-100 mb-6">
          ✦ AI-Powered Document Intelligence
        </span>
        <h1 className="text-6xl font-black tracking-tight text-slate-900 mb-5 leading-tight">
          Chat with your PDFs.<br />
          <span className="bg-gradient-to-r from-blue-600 to-cyan-400 bg-clip-text text-transparent">
            Powered by AI.
          </span>
        </h1>
        <p className="text-xl text-slate-500 max-w-xl mx-auto mb-10 leading-relaxed">
          Upload any PDF and have a natural conversation with it. Ask questions, get instant answers — grounded in your documents.
        </p>
        <div className="flex gap-4 justify-center flex-wrap">
          <Link href="/login" className="px-8 py-4 rounded-xl bg-gradient-to-r from-blue-600 to-cyan-400 text-white font-bold text-lg shadow-lg hover:opacity-90 transition">
            💬 Start Chatting
          </Link>
          <Link href="/login" className="px-8 py-4 rounded-xl border-2 border-blue-600 text-blue-600 font-bold text-lg hover:bg-blue-50 transition">
            ✨ Get Started
          </Link>
        </div>
      </section>

      {/* How it works */}
      <section className="bg-gradient-to-b from-sky-50 to-sky-100 px-16 py-20">
        <p className="text-center text-xs font-bold uppercase tracking-widest text-cyan-500 mb-3">How It Works</p>
        <h2 className="text-center text-4xl font-black text-slate-900 mb-3">
          Three steps to{" "}
          <span className="bg-gradient-to-r from-blue-600 to-cyan-400 bg-clip-text text-transparent">
            instant answers
          </span>
        </h2>
        <p className="text-center text-slate-500 mb-14 max-w-lg mx-auto">No setup, no complexity. Just upload, index, and ask.</p>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 max-w-5xl mx-auto">
          {[
            { n: "1", title: "Upload Your PDFs", body: "Go to your Admin panel and upload one or more PDF files. Any text-based PDF works." },
            { n: "2", title: "AI Indexes & Understands", body: "Documents are chunked, embedded with HuggingFace models, and stored in a local vector store." },
            { n: "3", title: "Ask Anything", body: "Open Chat and start asking. AskMyDocs finds the most relevant context and answers naturally." },
          ].map((s) => (
            <div key={s.n} className="bg-white rounded-2xl p-8 shadow-sm border border-blue-50 hover:-translate-y-1 transition">
              <div className="w-11 h-11 rounded-xl bg-gradient-to-br from-blue-600 to-cyan-400 text-white font-black text-lg flex items-center justify-center mb-5 shadow">
                {s.n}
              </div>
              <h3 className="font-bold text-slate-900 mb-2">{s.title}</h3>
              <p className="text-sm text-slate-500 leading-relaxed">{s.body}</p>
            </div>
          ))}
        </div>
      </section>

      {/* CTA */}
      <section className="mx-16 my-20 rounded-3xl bg-gradient-to-r from-blue-600 to-cyan-400 px-16 py-20 text-center shadow-2xl">
        <h2 className="text-4xl font-black text-white mb-4">Ready to talk to your documents?</h2>
        <p className="text-white/80 text-lg mb-10">Start chatting in seconds — no configuration required.</p>
        <div className="flex gap-4 justify-center flex-wrap">
          <Link href="/login" className="px-8 py-4 rounded-xl bg-white text-blue-600 font-bold text-lg shadow-lg hover:opacity-95 transition">
            💬 Open Chat
          </Link>
          <Link href="/login" className="px-8 py-4 rounded-xl border-2 border-white/50 text-white font-bold text-lg hover:bg-white/10 transition">
            🔐 Go to Admin
          </Link>
        </div>
      </section>

      {/* Footer */}
      <footer className="border-t border-blue-100 px-16 py-8 flex items-center justify-between flex-wrap gap-4">
        <span className="text-lg font-black bg-gradient-to-r from-blue-600 to-cyan-400 bg-clip-text text-transparent">
          📝 AskMyDocs
        </span>
        <p className="text-sm text-slate-400">Built with FastAPI · Next.js · ChromaDB · Groq</p>
        <p className="text-sm text-slate-400">© 2026 AskMyDocs. All rights reserved.</p>
      </footer>
    </main>
  );
}
