"use client";

import { useRouter } from "next/navigation";
import { useEffect } from "react";
import { useAuth } from "@/lib/auth";
import { chatApi, type HistoryMessage } from "@/lib/api";
import ChatWindow from "@/components/ChatWindow";

export default function ChatPage() {
  const { user, isLoading } = useAuth();
  const router = useRouter();

  useEffect(() => {
    if (!isLoading && !user) router.replace("/login");
  }, [user, isLoading, router]);

  if (isLoading || !user) return null;

  async function handleSend(question: string, history: HistoryMessage[]): Promise<string> {
    const res = await chatApi.send(question, history);
    return res.answer;
  }

  return (
    <div className="h-[calc(100vh-72px)]">
      <ChatWindow onSend={handleSend} placeholder="Ask a question or just say hi..." />
    </div>
  );
}
