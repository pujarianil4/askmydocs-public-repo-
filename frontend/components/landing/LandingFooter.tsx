import Link from "next/link";

const PRODUCT_LINKS = ["Features", "How it Works", "Use Cases", "Sign Up"];
const BUSINESS_LINKS = ["Embed Widget", "API Access", "Workspaces", "Share Links"];

export default function LandingFooter() {
  return (
    <footer className="bg-slate-950 border-t border-slate-800 px-6 md:px-16 py-12">
      <div className="max-w-6xl mx-auto grid grid-cols-1 md:grid-cols-3 gap-10">
        <div>
          <div className="text-xl font-black bg-gradient-to-r from-blue-400 to-cyan-400 bg-clip-text text-transparent mb-3">
            📝 AskMyDocs
          </div>
          <p className="text-sm text-slate-500 leading-relaxed mb-4">
            Chat with your documents, powered by AI.
          </p>
          <p className="text-xs text-slate-600">© 2026 AskMyDocs. All rights reserved.</p>
        </div>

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
        </div>
      </div>
    </footer>
  );
}
