import React, { useState } from 'react';
import { Eye, Link2, RotateCcw, Type, X } from 'lucide-react';

interface AccessibilityWidgetProps {
  fontScale: number;
  onFontScaleChange: (scale: number) => void;
  highContrast: boolean;
  onToggleHighContrast: () => void;
  underlineLinks: boolean;
  onToggleUnderlineLinks: () => void;
  onResetAll: () => void;
}

export const AccessibilityWidget: React.FC<AccessibilityWidgetProps> = ({
  fontScale,
  onFontScaleChange,
  highContrast,
  onToggleHighContrast,
  underlineLinks,
  onToggleUnderlineLinks,
  onResetAll,
}) => {
  const [open, setOpen] = useState(false);

  return (
    <div className="fixed right-0 top-1/2 -translate-y-1/2 z-40 flex items-center">
      {open && (
        <div
          role="dialog"
          aria-label="GIGW Accessibility Controls"
          className="mr-1 w-[264px] max-w-[82vw] bg-white border-2 border-civic-800 rounded-l-xl shadow-2xl p-4 text-ink space-y-3.5"
        >
          <div className="flex items-center justify-between border-b border-gray-200 pb-2">
            <div>
              <p className="text-[10px] font-bold uppercase tracking-wider text-amber-700">GIGW / WCAG 2.1 AA</p>
              <h4 className="text-sm font-bold text-civic-900">Accessibility Tools</h4>
            </div>
            <button
              type="button"
              onClick={() => setOpen(false)}
              aria-label="Close accessibility menu"
              className="p-1 rounded hover:bg-gray-100 text-gray-600"
            >
              <X className="w-4 h-4" />
            </button>
          </div>

          <div className="space-y-1.5">
            <p className="text-xs font-bold text-gray-700 flex items-center gap-1.5">
              <Type className="w-3.5 h-3.5 text-civic-800" />
              Text Size ({fontScale}%)
            </p>
            <div className="grid grid-cols-3 gap-1.5">
              {[
                { label: 'A- (93%)', val: 93 },
                { label: 'A (100%)', val: 100 },
                { label: 'A+ (108%)', val: 108 },
              ].map((opt) => (
                <button
                  key={opt.val}
                  type="button"
                  onClick={() => onFontScaleChange(opt.val)}
                  className={`py-1.5 px-2 rounded text-xs font-bold border transition ${
                    fontScale === opt.val
                      ? 'bg-civic-800 text-white border-civic-800'
                      : 'bg-gray-50 text-gray-800 border-gray-300 hover:bg-civic-50'
                  }`}
                >
                  {opt.label}
                </button>
              ))}
            </div>
          </div>

          <div className="space-y-2">
            <button
              type="button"
              onClick={onToggleHighContrast}
              className={`w-full px-3 py-2 rounded-lg border text-xs font-bold flex items-center justify-between transition ${
                highContrast
                  ? 'bg-civic-900 text-amber-300 border-amber-500'
                  : 'bg-gray-50 text-gray-800 border-gray-300 hover:bg-civic-50'
              }`}
            >
              <span className="inline-flex items-center gap-2">
                <Eye className="w-3.5 h-3.5" />
                High Contrast Surface
              </span>
              <span>{highContrast ? 'ON' : 'OFF'}</span>
            </button>

            <button
              type="button"
              onClick={onToggleUnderlineLinks}
              className={`w-full px-3 py-2 rounded-lg border text-xs font-bold flex items-center justify-between transition ${
                underlineLinks
                  ? 'bg-amber-600 text-white border-amber-700'
                  : 'bg-gray-50 text-gray-800 border-gray-300 hover:bg-civic-50'
              }`}
            >
              <span className="inline-flex items-center gap-2">
                <Link2 className="w-3.5 h-3.5" />
                Highlight Interactive Links
              </span>
              <span>{underlineLinks ? 'ON' : 'OFF'}</span>
            </button>
          </div>

          <button
            type="button"
            onClick={onResetAll}
            className="w-full py-1.5 px-3 rounded-lg bg-gray-100 hover:bg-gray-200 text-xs font-bold text-gray-700 inline-flex items-center justify-center gap-1.5"
          >
            <RotateCcw className="w-3.5 h-3.5" />
            Reset Accessibility
          </button>
        </div>
      )}

      {/* Floating Right-Edge Official GIGW Accessibility Tab */}
      <button
        type="button"
        onClick={() => setOpen(!open)}
        aria-label="Open Universal Accessibility Controls"
        title="Universal Accessibility Controls (GIGW)"
        className="w-9 h-10 sm:w-11 sm:h-12 bg-civic-800 hover:bg-civic-700 text-white border-l-2 border-y-2 border-amber-500 rounded-l-xl shadow-xl flex items-center justify-center focus:outline-none focus:ring-2 focus:ring-amber-400 transition"
      >
        {/* Universal Accessibility Icon SVG */}
        <svg className="w-6 h-6" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
          <circle cx="12" cy="4.5" r="2" fill="currentColor" stroke="none" />
          <path d="M5 8.5 L19 8.5" strokeLinecap="round" />
          <path d="M12 8.5 L12 14.5" strokeLinecap="round" />
          <path d="M12 14.5 L8.5 20.5" strokeLinecap="round" />
          <path d="M12 14.5 L15.5 20.5" strokeLinecap="round" />
        </svg>
      </button>
    </div>
  );
};
