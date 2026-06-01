# AskMyDocs — Feature Roadmap & Analysis

> Planning document covering all potential features, their real-world value, and how to implement them.

---

## Priority Tiers

| Tier | Label | Meaning |
|------|-------|---------|
| P0 | **Core** | Ships first, unlocks everything else |
| P1 | **High Value** | Strong ROI, realistic scope |
| P2 | **Growth** | Expands market, more complex |
| P3 | **Future** | Worth keeping in mind, not now |

---

## Individual User Features

---

### F-01 · Source Citations with Page Numbers
**Priority:** P0 · **Complexity:** Low

**The problem:** Users can't verify where an answer came from. They need to trust the AI blindly.

**The value:** Crucial for legal, medical, and financial docs. "The answer came from page 12 of your lease" is the difference between trusting the response and dismissing it.

**What it looks like:**
```
Answer: You can sublet with 30 days written notice to the landlord.

Sources:
  📄 lease-agreement.pdf · Page 12
  📄 lease-agreement.pdf · Page 34
```

**How to implement:**

Backend — the retriever already returns `sources: [{file, page}]`. Currently the frontend ignores them.

Frontend changes in `ChatWindow.tsx`:
- After each assistant message, render a collapsible "Sources" section
- Show filename + page number as small chips/badges
- Clicking a badge could highlight the relevant chunk (future)

API change — none needed, `ChatResponse` already includes `sources`.

```typescript
// In ChatWindow — add below each assistant bubble:
{msg.sources?.length > 0 && (
  <div className="flex gap-2 mt-2 flex-wrap">
    {msg.sources.map((s, i) => (
      <span key={i} className="text-xs px-2 py-1 rounded-full bg-slate-100 text-slate-500">
        📄 {s.file} · p.{s.page}
      </span>
    ))}
  </div>
)}
```

Backend — update `ChatWindow` interface to carry sources per message:
```typescript
interface HistoryMessage {
  role: "user" | "assistant";
  content: string;
  sources?: { file: string; page: number }[];
}
```

---

### F-02 · Auto Document Summary on Upload
**Priority:** P1 · **Complexity:** Low

**The problem:** After uploading a 100-page report, you have no idea what's in it until you start asking questions.

**The value:** Immediate orientation. Users see "This document covers: quarterly financials Q3 2025, revenue breakdown by region, risk factors" the moment upload completes.

**How to implement:**

After indexing, take the first N chunks (covering the first ~10 pages) and run a summarisation prompt:

`backend/core/summariser.py` (new file):
```python
from core.llm import get_llm_response

SUMMARY_PROMPT = """Summarise this document in 3-4 sentences. Be specific — name the topics, people, dates, and key figures it covers. Do not use vague language like "this document discusses". Write as if you are describing it to a colleague who needs to decide if it's relevant.

Document excerpt:
{text}

Summary:"""

def summarise_document(chunks: list[str]) -> str:
    # Use first 8 chunks (~first 8,000 tokens of content)
    sample = "\n\n".join(chunks[:8])
    return get_llm_response(SUMMARY_PROMPT.format(text=sample))
```

Schema — add `summary` to document metadata in ChromaDB:
- Store as a metadata field on the first chunk of each document
- Or store in a new SQLite table: `document_summaries(user_id, filename, summary, created_at)`

API — `GET /api/documents/` returns `[{name, chunks, summary}]`

Frontend — show summary below each document name in the Documents page as expandable text.

---

### F-03 · Multiple File Types
**Priority:** P1 · **Complexity:** Medium

**The problem:** People don't only have PDFs. Word docs, PowerPoints, Excel sheets, and web pages all contain knowledge worth querying.

**Supported formats to add:**

| Format | Library | Notes |
|--------|---------|-------|
| `.docx` | `python-docx` | Word documents |
| `.pptx` | `python-pptx` | PowerPoint — extract slide text |
| `.txt` / `.md` | stdlib | Trivial |
| `.xlsx` | `openpyxl` | Excel — convert tables to text |
| Web URL | `httpx` + `beautifulsoup4` | Scrape and clean HTML |

**How to implement:**

`backend/core/extractor.py` (new file — replaces PDF-only logic in embedder):
```python
def extract_text(file_bytes: bytes, filename: str) -> list[dict]:
    ext = filename.rsplit(".", 1)[-1].lower()
    if ext == "pdf":
        return _extract_pdf(file_bytes, filename)
    elif ext == "docx":
        return _extract_docx(file_bytes, filename)
    elif ext == "pptx":
        return _extract_pptx(file_bytes, filename)
    elif ext in ("txt", "md"):
        return _extract_text(file_bytes, filename)
    elif ext == "xlsx":
        return _extract_xlsx(file_bytes, filename)
    else:
        raise ValueError(f"Unsupported file type: .{ext}")
```

`backend/requirements.txt` additions:
```
python-docx
python-pptx
openpyxl
beautifulsoup4
```

Frontend — update file input `accept` attribute:
```tsx
accept=".pdf,.docx,.pptx,.txt,.md,.xlsx"
```

---

### F-04 · Conversation Export
**Priority:** P2 · **Complexity:** Low

**The problem:** People want to save a useful chat session — share it with a colleague, keep a record, paste into a report.

**Export formats:**
- **Markdown** — clean text, works everywhere
- **PDF** — formatted, shareable

**How to implement:**

Frontend-only feature. No backend change needed.

```typescript
// Export as markdown
function exportChat(messages: HistoryMessage[]) {
  const lines = messages.map(m =>
    `**${m.role === "user" ? "You" : "AskMyDocs"}:** ${m.content}`
  );
  const blob = new Blob([lines.join("\n\n")], { type: "text/markdown" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = `chat-${Date.now()}.md`;
  a.click();
}
```

For PDF export — use `jspdf` or `@react-pdf/renderer` on the frontend.

---

### F-05 · Answer Confidence Indicator
**Priority:** P2 · **Complexity:** Low

**The problem:** Users can't tell if the answer is well-grounded or a guess.

**The value:** A simple "High / Medium / Low" confidence badge next to the answer builds trust and signals when to double-check.

**How to implement:**

Use the relevance scores already returned by `similarity_search_with_score`:

```python
# In retriever.py — calculate confidence from scores
def _confidence(scores: list[float]) -> str:
    if not scores:
        return "general"
    best = min(scores)  # lower distance = more similar
    if best < 0.3:
        return "high"
    elif best < 0.55:
        return "medium"
    else:
        return "low"
```

Add `confidence: str` to `ChatResponse` schema and return it.

Frontend — show a small badge:
```tsx
const badge = {
  high: "bg-green-50 text-green-600",
  medium: "bg-yellow-50 text-yellow-600",
  low: "bg-red-50 text-red-600",
  general: "bg-slate-100 text-slate-500",
};
```

---

## Business Features

---

### F-06 · Workspaces / Collections
**Priority:** P1 · **Complexity:** Medium

**The problem:** A business has dozens of document categories — Legal, HR, Product, Finance. Right now everything sits in one flat list.

**The value:** Users can organise docs by project or department. Chat can be scoped to a specific workspace.

**How to implement:**

Database — new table:
```sql
CREATE TABLE workspaces (
  id            INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id       INTEGER NOT NULL REFERENCES users(id),
  name          TEXT NOT NULL,
  created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

ChromaDB — collection naming changes from `user_{id}` to `user_{id}_workspace_{workspace_id}`.

API:
```
POST   /api/workspaces          — create workspace
GET    /api/workspaces          — list user's workspaces
DELETE /api/workspaces/{id}     — delete workspace
POST   /api/documents/upload?workspace_id={id}
GET    /api/documents?workspace_id={id}
POST   /api/chat?workspace_id={id}
```

Frontend — workspace selector dropdown on the Documents and Chat pages.

Share links become workspace-scoped: `GET /api/share/{token}` returns which workspace is shared.

---

### F-07 · Embedded Chat Widget
**Priority:** P1 · **Complexity:** Medium-High

**The problem:** Businesses want a chatbot on their own website powered by their documents — without users leaving to use AskMyDocs.

**The value:** This is the biggest B2B lever. A business uploads their support docs, drops a script tag on their site, and their customers get instant answers. Replaces a support ticket.

**What it looks like for the business:**
1. Upload docs → go to Documents page → click "Get embed code"
2. Copy `<script src="https://askmydocs.com/widget.js" data-token="abc123"></script>`
3. Paste on their website
4. A chat bubble appears in the bottom-right corner

**How to implement:**

`frontend/public/widget.js` — standalone script that:
- Injects a floating button into the host page's DOM
- On click, opens an iframe pointing to `/embed/{token}`
- Styled to not conflict with the host page

`frontend/app/embed/[token]/page.tsx` — stripped-down chat UI:
- No navbar
- No footer
- Just the chat window using `shareApi.chat(token, question, history)`
- Minimal, embeddable design

`backend/routers/share.py` — already has the public chat endpoint, no changes needed.

`frontend/components/landing/EmbedCodeCard.tsx`:
```tsx
<pre className="bg-slate-900 text-green-400 rounded-xl p-4 text-sm">
  {`<script src="https://askmydocs.com/widget.js"
  data-token="${user.share_token}">
</script>`}
</pre>
```

Security considerations:
- Widget only works if the token is valid
- Rate limiting per token (prevent abuse)
- CORS must allow the host page's origin

---

### F-08 · Team Accounts & Shared Workspaces
**Priority:** P2 · **Complexity:** High

**The problem:** Right now every user is isolated. A team can't share a knowledge base internally without using the public share link (which is read-only for everyone).

**The value:** A company account where the admin uploads docs and teammates can all chat with them — without exposing it publicly.

**Roles:**
- **Owner** — full access, billing, can invite members
- **Admin** — manage docs, invite members
- **Member** — chat only, read access

**How to implement:**

Database additions:
```sql
CREATE TABLE organisations (
  id    INTEGER PRIMARY KEY AUTOINCREMENT,
  name  TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE org_members (
  org_id  INTEGER REFERENCES organisations(id),
  user_id INTEGER REFERENCES users(id),
  role    TEXT NOT NULL CHECK (role IN ('owner', 'admin', 'member')),
  PRIMARY KEY (org_id, user_id)
);
```

ChromaDB — org-level collections: `org_{org_id}_workspace_{workspace_id}`

API additions:
```
POST /api/org                  — create org
POST /api/org/invite           — invite member by email
GET  /api/org/members          — list members
POST /api/org/chat             — chat with org's knowledge base (member-only)
```

Invite flow:
1. Admin enters email
2. System sends invite link (token-based, expires in 48h)
3. Invited user registers or logs in and is added to the org

---

### F-09 · API Access
**Priority:** P1 · **Complexity:** Low-Medium

**The problem:** Developers want to integrate AskMyDocs into their own apps — Slack bots, internal tools, custom interfaces.

**The value:** Opens an entire developer market. A developer can build a Slack bot that answers questions from their company docs using the AskMyDocs API.

**How to implement:**

API keys table:
```sql
CREATE TABLE api_keys (
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id    INTEGER REFERENCES users(id),
  key_hash   TEXT UNIQUE NOT NULL,   -- store hashed, display prefix only
  label      TEXT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  last_used  TIMESTAMP
);
```

Auth — FastAPI dependency that accepts either JWT Bearer OR `X-API-Key` header:
```python
def get_current_user_id(
    authorization: str = Header(None),
    x_api_key: str = Header(None),
) -> int:
    if x_api_key:
        return _verify_api_key(x_api_key)
    if authorization:
        return _verify_jwt(authorization)
    raise HTTPException(401)
```

Key generation:
```python
import secrets
def generate_api_key() -> tuple[str, str]:
    raw = "amd_" + secrets.token_urlsafe(32)
    hashed = hashlib.sha256(raw.encode()).hexdigest()
    return raw, hashed  # return raw once, store hash
```

Frontend — "API Keys" section in Documents page:
- Create key (with label)
- View prefix (`amd_abc123...` — show first 12 chars only)
- Revoke key

API docs — serve OpenAPI spec at `/api/docs` (FastAPI does this automatically).

---

### F-10 · Analytics Dashboard
**Priority:** P2 · **Complexity:** Medium

**The problem:** Businesses using the embed widget or share link have no idea who is asking what, which documents are useful, or where the knowledge gaps are.

**The value:** "Your most asked question this week was 'What is the return policy?' — 47 times" is directly actionable.

**What to track:**

| Metric | How |
|--------|-----|
| Questions asked per day | Log each chat request |
| Top questions | Store question text, group by semantic similarity |
| Which documents are cited most | Already in `sources` response |
| Questions with no relevant documents found | When retriever falls back to general prompt |
| Unique visitors on shared links | IP hash per day (privacy-safe) |

**How to implement:**

Database:
```sql
CREATE TABLE chat_events (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id     INTEGER REFERENCES users(id),
  workspace_id INTEGER,
  question    TEXT,
  had_context BOOLEAN,   -- did retriever find relevant docs?
  sources     TEXT,      -- JSON array of {file, page}
  via_share   BOOLEAN,
  created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

Backend — log every `get_answer` call (fire-and-forget, doesn't block response):
```python
import asyncio
def log_event(user_id, question, had_context, sources):
    # insert into chat_events asynchronously
```

API:
```
GET /api/analytics/summary    — total questions, active days, top docs
GET /api/analytics/questions  — recent questions with context flag
```

Frontend — simple analytics page with:
- Total questions this month
- Chart: questions per day (last 30 days) — use `recharts`
- Top cited documents (bar chart)
- Unanswered questions list (had_context = false)

---

### F-11 · Password-Protected Share Links
**Priority:** P2 · **Complexity:** Low

**The problem:** The current share link is fully public. Sometimes you want to share with a specific group — clients, a team — without making it open to the entire internet.

**How to implement:**

Database — add to `users` table (or a `share_settings` table):
```sql
ALTER TABLE users ADD COLUMN share_password_hash TEXT;
```

Backend — `GET /api/share/{token}` returns `{ requires_password: true }` if set.
`POST /api/share/{token}/unlock` — accepts `{password}`, returns a short-lived session token for that share.

Frontend — `shared/[token]/page.tsx` checks `requires_password`. If true, shows a password gate before the chat UI.

---

### F-12 · Custom Branding on Share Links
**Priority:** P3 · **Complexity:** Low

**The problem:** A business sharing `askmydocs.com/shared/abc123` looks unpolished to their customers.

**The value:** They want their logo, their colors, their company name — not AskMyDocs branding.

**How to implement:**

Database — `share_settings` table:
```sql
CREATE TABLE share_settings (
  user_id      INTEGER PRIMARY KEY REFERENCES users(id),
  brand_name   TEXT,
  brand_logo   TEXT,    -- URL or base64
  accent_color TEXT     -- hex color, e.g. "#e63946"
);
```

Backend — include in `GET /api/share/{token}` response:
```json
{
  "owner_email": "ceo@company.com",
  "brand_name": "Acme Corp Support",
  "brand_logo": "https://...",
  "accent_color": "#e63946"
}
```

Frontend — `shared/[token]/page.tsx` renders brand name and logo instead of "AskMyDocs" when provided. Uses `accent_color` for the gradient.

---

### F-13 · Slack / Teams Integration
**Priority:** P3 · **Complexity:** High

**The problem:** Teams live in Slack. They don't want to leave Slack to ask a document question.

**The value:** `/ask What is our PTO policy?` — answered directly in the channel.

**How to implement:**

This requires API access (F-09) as a prerequisite.

Slack app setup:
1. Register a Slack app, configure a slash command `/ask`
2. Slack sends a POST to `https://askmydocs.com/api/integrations/slack`
3. AskMyDocs calls `get_answer(question, user_id)` using the API key stored in Slack app config
4. Returns the answer as a Slack message

```python
# backend/routers/integrations.py
@router.post("/slack")
async def slack_command(request: Request):
    form = await request.form()
    question = form["text"]
    api_key = get_slack_api_key(form["team_id"])  # stored during setup
    user_id = verify_api_key(api_key)
    result = get_answer(question, user_id)
    return {"text": result["answer"]}
```

Teams integration follows the same pattern via Microsoft Bot Framework.

---

## Implementation Order (Recommended)

```
Phase 1 — Polish what exists
  F-01  Source citations          (1 day — frontend only)
  F-05  Confidence indicator      (1 day — small backend + frontend)
  F-04  Conversation export       (half day — frontend only)

Phase 2 — Expand capabilities
  F-02  Auto document summary     (2 days)
  F-03  Multiple file types       (3 days)
  F-09  API access                (2 days)

Phase 3 — Business features
  F-06  Workspaces / Collections  (4 days)
  F-07  Embedded chat widget      (4 days)
  F-11  Password-protected links  (1 day)
  F-12  Custom branding           (2 days)

Phase 4 — Platform scale
  F-08  Team accounts             (1 week)
  F-10  Analytics dashboard       (1 week)
  F-13  Slack / Teams integration (1 week)
```

---

## Feature Value Matrix

| Feature | Individual Value | Business Value | Complexity | Priority |
|---------|-----------------|----------------|------------|----------|
| F-01 Source citations | ★★★★★ | ★★★★☆ | Low | P0 |
| F-02 Auto summary | ★★★★☆ | ★★★☆☆ | Low | P1 |
| F-03 Multiple file types | ★★★★★ | ★★★★★ | Medium | P1 |
| F-04 Export chat | ★★★☆☆ | ★★☆☆☆ | Low | P2 |
| F-05 Confidence score | ★★★☆☆ | ★★★★☆ | Low | P2 |
| F-06 Workspaces | ★★☆☆☆ | ★★★★★ | Medium | P1 |
| F-07 Embed widget | ★☆☆☆☆ | ★★★★★ | High | P1 |
| F-08 Team accounts | ★☆☆☆☆ | ★★★★★ | High | P2 |
| F-09 API access | ★★☆☆☆ | ★★★★★ | Low-Med | P1 |
| F-10 Analytics | ★★☆☆☆ | ★★★★★ | Medium | P2 |
| F-11 Password links | ★★★☆☆ | ★★★★☆ | Low | P2 |
| F-12 Custom branding | ★☆☆☆☆ | ★★★★★ | Low | P3 |
| F-13 Slack/Teams | ★★☆☆☆ | ★★★★★ | High | P3 |

---

## The Highest-ROI Bet

If only one feature beyond Phase 1 gets built, it should be **F-07 — Embedded Chat Widget**.

It's the only feature that turns AskMyDocs from a destination (users come here) into infrastructure (businesses deploy it everywhere). That's the difference between a tool and a platform.
