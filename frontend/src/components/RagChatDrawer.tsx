import React, { useState } from 'react';
import { Bot, ExternalLink, Loader2, RotateCcw, Send, Sparkles, X } from 'lucide-react';
import { sendRagChat } from '../api';
import type { ChatMessage, ComplianceReport } from '../types';
import { SimpleMarkdown } from './SimpleMarkdown';

function buildWelcomeMessage(report: ComplianceReport | null): ChatMessage {
  if (!report) {
    return {
      role: 'assistant',
      content:
        'Namaste! I am **NirmanSetu AI**, grounded in **Hyderabad Building Rules** (G.O.168/2012 through **G.O.95/2026**, **Oct 7, 2026 Fire Circular Rc.3455/MSB/2026**, and any active Gazette orders). Run an audit or upload PDFs to start a dedicated building-specific Q&A thread, or ask any general Telangana building rule question now.',
      used_gemini: true,
    };
  }
  return {
    role: 'assistant',
    content:
      `Namaste! Dedicated session initialized for **${report.project_title}** (\`${report.report_id}\`).\n\n` +
      `• **Verdict:** **${report.overall_verdict.replace(/_/g, ' ')}** (${report.readiness_score_pct}% Readiness)\n` +
      `• **Authority:** ${report.jurisdiction.sanctioning_authority}\n\n` +
      `Ask me anything specific to this building's compliance findings, setback/TDR math, fees, or governing Telangana G.O. clauses.`,
    used_gemini: true,
  };
}

export const RagChatDrawer: React.FC<{
  open: boolean;
  onClose: () => void;
  report: ComplianceReport | null;
}> = ({ open, onClose, report }) => {
  // Separate isolated chat thread for every single verification / report_id!
  const sessionKey = report ? report.report_id : 'general-lobby';
  const [threadsBySession, setThreadsBySession] = useState<Record<string, ChatMessage[]>>({});
  const [inputBySession, setInputBySession] = useState<Record<string, string>>({});
  const [loading, setLoading] = useState(false);

  if (!open) return null;

  const messages: ChatMessage[] = threadsBySession[sessionKey] || [buildWelcomeMessage(report)];
  const currentInput = inputBySession[sessionKey] || '';

  const setCurrentMessages = (next: ChatMessage[]) => {
    setThreadsBySession((prev) => ({ ...prev, [sessionKey]: next }));
  };

  const resetCurrentThread = () => {
    setThreadsBySession((prev) => ({ ...prev, [sessionKey]: [buildWelcomeMessage(report)] }));
    setInputBySession((prev) => ({ ...prev, [sessionKey]: '' }));
  };

  const starters = report
    ? [
        `Why did ${report.project_title.split('—')[0].trim()} get ${report.overall_verdict.replace(/_/g, ' ')}?`,
        'Which latest Telangana GO amendments or Gazette updates affected this project?',
        'Explain my exact setback, parking, and mandatory TDR calculations',
        'How can I fix every violation or missing NOC to get 100% ready?',
      ]
    : [
        'Explain mandatory TDR under G.O.Ms.No.95 dt 21-03-2026',
        'What changed in the Oct 7, 2026 Residential Fire NOC circular?',
        'How does the 2026 CURE 3-Corporation & 10-floor HMDA split work?',
      ];

  const ask = async (q: string) => {
    const trimmed = q.trim();
    if (!trimmed || loading) return;
    const nextHist: ChatMessage[] = [...messages, { role: 'user', content: trimmed }];
    setCurrentMessages(nextHist);
    setInputBySession((prev) => ({ ...prev, [sessionKey]: '' }));
    setLoading(true);
    try {
      const res = await sendRagChat(trimmed, report?.report_id, nextHist);
      setThreadsBySession((prev) => ({
        ...prev,
        [sessionKey]: [
          ...nextHist,
          {
            role: 'assistant',
            content: res.answer_markdown,
            citations: res.citations,
            used_gemini: res.used_gemini,
          },
        ],
      }));
    } catch {
      setThreadsBySession((prev) => ({
        ...prev,
        [sessionKey]: [
          ...nextHist,
          {
            role: 'assistant',
            content: 'Unable to reach NirmanSetu RAG Assistant backend. Please ensure FastAPI is running on port 8000.',
          },
        ],
      }));
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="fixed inset-y-0 right-0 z-50 w-full max-w-lg h-[100dvh] bg-parchment border-l border-borderwarm shadow-2xl flex flex-col">
      {/* Header showing isolated project thread */}
      <div className="px-3.5 sm:px-5 py-3 sm:py-4 bg-civic-800 text-white flex items-center justify-between gap-2 shrink-0">
        <div className="flex items-center gap-2.5 min-w-0">
          <div className="w-9 h-9 rounded-lg bg-civic-700 border border-civic-600 flex items-center justify-center shrink-0">
            <Bot className="w-5 h-5" />
          </div>
          <div className="min-w-0">
            <h3 className="font-serif text-lg leading-tight font-semibold truncate">NirmanSetu RAG Assistant</h3>
            <p className="text-[11px] text-civic-100 opacity-90 truncate">
              {report ? `Isolated Thread • ${report.report_id}` : 'General Regulatory Thread (No Project Selected)'}
            </p>
          </div>
        </div>
        <div className="flex items-center gap-1 shrink-0">
          <button
            onClick={resetCurrentThread}
            className="px-2.5 py-1 rounded-lg text-[11px] font-semibold bg-civic-700 hover:bg-civic-600 transition inline-flex items-center gap-1"
            title="Start a fresh chat thread for this session"
          >
            <RotateCcw className="w-3.5 h-3.5" />
            Reset
          </button>
          <button onClick={onClose} className="p-1.5 rounded-lg hover:bg-civic-700 transition" aria-label="Close chat">
            <X className="w-5 h-5" />
          </button>
        </div>
      </div>

      {report && (
        <div className="px-4 py-2 bg-[#EFF5F0] border-b border-borderwarm text-[11px] text-civic-900 flex items-center justify-between gap-2">
          <span className="font-medium truncate">
            Project Context: <strong>{report.project_title}</strong>
          </span>
          <span className="font-mono text-[10px] bg-white border border-borderwarm px-2 py-0.5 rounded shrink-0">
            {report.overall_verdict.replace(/_/g, ' ')}
          </span>
        </div>
      )}

      {/* Messages */}
      <div className="flex-1 overflow-y-auto p-4 space-y-4">
        {messages.map((m, idx) => (
          <div key={idx} className={`flex flex-col ${m.role === 'user' ? 'items-end' : 'items-start'}`}>
            <div
              className={`max-w-[92%] rounded-xl px-4 py-3 text-sm leading-relaxed ${
                m.role === 'user'
                  ? 'bg-civic-800 text-white'
                  : 'bg-white border border-borderwarm text-ink shadow-sm'
              }`}
            >
              <SimpleMarkdown content={m.content} invert={m.role === 'user'} />
            </div>
            {m.citations && m.citations.length > 0 && (
              <div className="mt-1.5 flex flex-wrap gap-1.5 max-w-[92%]">
                {Array.from(new Map(m.citations.map((x) => [x.section_heading, x])).values())
                  .slice(0, 3)
                  .map((c, ci) => (
                    <a
                      key={ci}
                      href={c.official_url || '#'}
                      target="_blank"
                      rel="noreferrer"
                      className="inline-flex items-center gap-1 text-[10px] font-mono px-2 py-0.5 rounded-full bg-civic-50 border border-borderwarm text-civic-800 hover:bg-civic-100 transition"
                      title={`${c.kb_file} — ${c.section_heading}`}
                    >
                      <Sparkles className="w-2.5 h-2.5 shrink-0" />
                      <span className="truncate max-w-[175px]">{c.section_heading}</span>
                      {c.official_url && <ExternalLink className="w-2.5 h-2.5 shrink-0" />}
                    </a>
                  ))}
              </div>
            )}
          </div>
        ))}
        {loading && (
          <div className="flex items-center gap-2 text-xs text-muted px-2">
            <Loader2 className="w-4 h-4 animate-spin text-civic-700" />
            Retrieving official GO clauses &amp; composing cited answer...
          </div>
        )}
      </div>

      {/* Quick Prompts */}
      <div className="px-4 py-2 border-t border-borderwarm bg-ivory flex flex-wrap gap-1.5">
        {starters.map((s) => (
          <button
            key={s}
            onClick={() => ask(s)}
            className="text-[11px] px-2.5 py-1 rounded-full bg-white border border-borderwarm text-civic-800 hover:bg-civic-100 transition text-left"
          >
            {s}
          </button>
        ))}
      </div>

      {/* Composer */}
      <form
        onSubmit={(e) => {
          e.preventDefault();
          ask(currentInput);
        }}
        className="p-3 pb-[max(0.75rem,env(safe-area-inset-bottom))] border-t border-borderwarm bg-white flex gap-2 shrink-0"
      >
        <input
          value={currentInput}
          onChange={(e) => setInputBySession((prev) => ({ ...prev, [sessionKey]: e.target.value }))}
          placeholder="Ask why a rule failed, TDR math, or latest GO..."
          className="gov-input flex-1"
        />
        <button type="submit" disabled={loading || !currentInput.trim()} className="btn-civic px-4 py-2 flex items-center gap-1.5 text-sm">
          <Send className="w-4 h-4" />
        </button>
      </form>
    </div>
  );
};
