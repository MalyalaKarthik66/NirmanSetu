import React from 'react';

function normalizeLatexMath(input: string): string {
  // Converts occasional inline $...$ LaTeX emitted by LLMs into clean plain Unicode
  return input.replace(/\$([^$\n]+)\$/g, (_match, expr: string) =>
    expr
      .replace(/\\text\{([^}]*)\}/g, '$1')
      .replace(/\\mathrm\{([^}]*)\}/g, '$1')
      .replace(/\\leq?/g, '≤')
      .replace(/\\geq?/g, '≥')
      .replace(/\\times/g, '×')
      .replace(/\\approx/g, '≈')
      .replace(/\\pm/g, '±')
      .replace(/\\%/g, '%')
      .trim()
  );
}

function renderInline(text: string): React.ReactNode[] {
  const cleaned = normalizeLatexMath(text);
  // Splits **bold** and `code` tokens cleanly without innerHTML
  const parts = cleaned.split(/(\*\*[^*]+\*\*|`[^`]+`)/g);
  return parts.map((part, i) => {
    if (part.startsWith('**') && part.endsWith('**')) {
      return <strong key={i} className="font-semibold text-ink">{part.slice(2, -2)}</strong>;
    }
    if (part.startsWith('`') && part.endsWith('`')) {
      return (
        <code key={i} className="font-mono text-[11.5px] bg-civic-50 border border-borderwarm px-1 py-0.5 rounded text-civic-900">
          {part.slice(1, -1)}
        </code>
      );
    }
    return <React.Fragment key={i}>{part}</React.Fragment>;
  });
}

export const SimpleMarkdown: React.FC<{ content: string; invert?: boolean }> = ({ content, invert }) => {
  if (invert) return <span>{content}</span>;
  const lines = content.split('\n');
  return (
    <div className="space-y-1.5 text-sm leading-relaxed">
      {lines.map((raw, idx) => {
        const line = raw.trim();
        if (!line) return <div key={idx} className="h-1" />;
        if (line === '---' || line === '***') return <hr key={idx} className="border-borderwarm my-2" />;
        if (line.startsWith('### ')) {
          return (
            <h4 key={idx} className="font-serif text-base font-semibold text-civic-900 pt-1">
              {renderInline(line.slice(4))}
            </h4>
          );
        }
        if (line.startsWith('## ')) {
          return (
            <h3 key={idx} className="font-serif text-lg font-semibold text-civic-900 pt-1">
              {renderInline(line.slice(3))}
            </h3>
          );
        }
        if (/^[-*•]\s+/.test(line)) {
          return (
            <div key={idx} className="flex items-start gap-2 pl-1">
              <span className="text-civic-700 font-bold mt-0.5">•</span>
              <span>{renderInline(line.replace(/^[-*•]\s+/, ''))}</span>
            </div>
          );
        }
        if (/^\d+\.\s+/.test(line)) {
          const m = line.match(/^(\d+\.)\s+(.*)$/);
          return (
            <div key={idx} className="flex items-start gap-2 pl-1">
              <span className="font-mono text-xs font-bold text-civic-800 mt-0.5">{m?.[1]}</span>
              <span>{renderInline(m?.[2] || line)}</span>
            </div>
          );
        }
        return <p key={idx}>{renderInline(line)}</p>;
      })}
    </div>
  );
};
