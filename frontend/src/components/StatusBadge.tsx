import React from 'react';
import { AlertTriangle, CheckCircle2, FileWarning, Scale, ShieldAlert, Sparkles } from 'lucide-react';

export const StatusBadge: React.FC<{ status: string; label?: string }> = ({ status, label }) => {
  const s = status.toUpperCase();
  let cls = 'bg-[#E4F0E8] text-[#1E5631] border-[#B8D7C2]';
  let icon = <CheckCircle2 className="w-3.5 h-3.5" />;
  let text = label || status.replace(/_/g, ' ');

  if (s === 'CONFLICT_RESOLVED' || s === 'AMENDMENT_WIN') {
    cls = 'bg-[#FBF0D9] text-[#8E5700] border-[#E6CFA0]';
    icon = <Sparkles className="w-3.5 h-3.5" />;
  } else if (s === 'MISSING_DOCUMENT' || s === 'CONDITIONAL_SHORTFALL') {
    cls = 'bg-[#FBF0D9] text-[#8E5700] border-[#E6CFA0]';
    icon = <FileWarning className="w-3.5 h-3.5" />;
  } else if (s === 'VIOLATION' || s === 'DISCREPANCY' || s === 'REJECTED_PRE_SCRUTINY' || s === 'REJECTED') {
    cls = 'bg-[#FBE7E5] text-[#A6261E] border-[#E8BCB8]';
    icon = <AlertTriangle className="w-3.5 h-3.5" />;
  } else if (s === 'HARD_REJECT') {
    cls = 'bg-[#F9D8D5] text-[#861812] border-[#DC9B95]';
    icon = <ShieldAlert className="w-3.5 h-3.5" />;
  } else if (s === 'OFFICER_REVIEW' || s === 'NEEDS_OFFICER_REVIEW' || s === 'PENDING' || s === 'FIELD_INSPECTION_ORDERED') {
    cls = 'bg-[#E8EEF5] text-[#1F4470] border-[#BDD0E4]';
    icon = <Scale className="w-3.5 h-3.5" />;
  }

  return (
    <span className={`inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full border text-[11px] font-semibold tracking-wide uppercase whitespace-nowrap ${cls}`}>
      {icon}
      {text}
    </span>
  );
};
