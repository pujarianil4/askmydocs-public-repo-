const API_BASE = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

function getToken(): string | null {
  if (typeof window === "undefined") return null;
  return localStorage.getItem("access_token");
}

async function apiFetch<T>(path: string, options: RequestInit = {}): Promise<T> {
  const token = getToken();
  const headers: Record<string, string> = {
    ...(options.headers as Record<string, string>),
  };
  if (token) headers["Authorization"] = `Bearer ${token}`;
  if (!(options.body instanceof FormData)) {
    headers["Content-Type"] = "application/json";
  }

  const res = await fetch(`${API_BASE}${path}`, { ...options, headers });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: "Request failed" }));
    throw new Error(err.detail ?? "Request failed");
  }
  return res.json() as Promise<T>;
}

// ── Auth ──────────────────────────────────────────────────────────────────

export interface User {
  id: number;
  email: string;
  share_token: string;
}

export interface TokenResponse {
  access_token: string;
  token_type: string;
  user: User;
}

export const authApi = {
  register: (email: string, password: string) =>
    apiFetch<TokenResponse>("/api/auth/register", {
      method: "POST",
      body: JSON.stringify({ email, password }),
    }),

  login: (email: string, password: string) =>
    apiFetch<TokenResponse>("/api/auth/login", {
      method: "POST",
      body: JSON.stringify({ email, password }),
    }),

  me: () => apiFetch<User>("/api/auth/me"),
};

// ── Documents ─────────────────────────────────────────────────────────────

export interface DocumentInfo {
  name: string;
  chunks: number;
}

export interface UploadResponse {
  num_files: number;
  num_chunks: number;
  warnings: string[];
}

export const documentsApi = {
  upload: (files: File[]) => {
    const form = new FormData();
    files.forEach((f) => form.append("files", f));
    return apiFetch<UploadResponse>("/api/documents/upload", {
      method: "POST",
      body: form,
    });
  },

  list: () => apiFetch<DocumentInfo[]>("/api/documents/"),

  deleteAll: () =>
    apiFetch<{ message: string }>("/api/documents/", { method: "DELETE" }),
};

// ── Chat ──────────────────────────────────────────────────────────────────

export interface Source {
  file: string;
  page: number;
}

export interface ChatResponse {
  answer: string;
  sources: Source[];
}

export interface HistoryMessage {
  role: "user" | "assistant";
  content: string;
}

export const chatApi = {
  send: (question: string, history: HistoryMessage[] = []) =>
    apiFetch<ChatResponse>("/api/chat/", {
      method: "POST",
      body: JSON.stringify({ question, history }),
    }),
};

// ── Share ─────────────────────────────────────────────────────────────────

export const shareApi = {
  getInfo: (token: string) =>
    apiFetch<{ owner_email: string }>(`/api/share/${token}`),

  chat: (token: string, question: string, history: HistoryMessage[] = []) =>
    apiFetch<ChatResponse>(`/api/share/${token}/chat`, {
      method: "POST",
      body: JSON.stringify({ question, history }),
    }),
};
