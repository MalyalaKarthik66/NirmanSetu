import { GAZETTE_URL } from '../siteConfig';
import React, { useEffect, useState } from 'react';
import {
  ArrowRight,
  BookOpen,
  Calendar,
  ChevronLeft,
  ChevronRight,
  ExternalLink,
  FileUp,
  MapPin,
  Newspaper,
  Radio,
  ShieldCheck,
} from 'lucide-react';
import { fetchGovNews, type GovNewsItem } from '../api';
import type { PortalRoute } from './GovHeader';

interface NewsFeedViewProps {
  onNavigate: (route: PortalRoute) => void;
}

export const NewsFeedView: React.FC<NewsFeedViewProps> = ({ onNavigate }) => {
  const [categories, setCategories] = useState<string[]>(['ALL']);
  const [selectedCat, setSelectedCat] = useState<string>('ALL');
  const [items, setItems] = useState<GovNewsItem[]>([]);
  const [currentIdx, setCurrentIdx] = useState<number>(0);
  const [loading, setLoading] = useState<boolean>(true);

  useEffect(() => {
    setLoading(true);
    fetchGovNews(selectedCat)
      .then((data) => {
        setCategories(data.categories || ['ALL']);
        setItems(data.items || []);
        setCurrentIdx(0);
      })
      .finally(() => setLoading(false));
  }, [selectedCat]);

  // Keyboard Left / Right arrow navigation for Way2News-style card flipping
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (!items.length) return;
      if (e.key === 'ArrowRight') {
        setCurrentIdx((prev) => (prev + 1) % items.length);
      } else if (e.key === 'ArrowLeft') {
        setCurrentIdx((prev) => (prev - 1 + items.length) % items.length);
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [items]);

  const current = items[currentIdx] || null;

  return (
    <div className="space-y-6">
      {/* Official Page Header */}
      <div className="gov-card p-6 border-l-4 border-l-amber-600 flex flex-wrap items-center justify-between gap-4">
        <div>
          <div className="inline-flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-amber-700">
            <Radio className="w-3.5 h-3.5 animate-pulse text-emerald-700" />
            MA&amp;UD Daily Civic Bulletin • Short 60–100 Word Digest Format
          </div>
          <h1 className="font-serif text-2xl sm:text-3xl font-bold text-civic-900 mt-1">
            Telangana Construction, Building Rules &amp; Government News Feed
          </h1>
          <p className="text-xs sm:text-sm text-muted mt-1">
            Read verified 60–100 word updates on new Government Orders, municipal circulars, HYDRAA FTL norms, Fire NOCs &amp; TDR rules. Click <strong>Next Story</strong> (or press <kbd className="px-1.5 py-0.5 bg-gray-100 border rounded font-mono text-[11px]">&rarr;</kbd>) to flip through daily updates.
          </p>
        </div>

        <button
          type="button"
          onClick={() => onNavigate('UPLOAD')}
          className="btn-civic px-4 py-2.5 text-xs inline-flex items-center gap-2 shrink-0"
        >
          <FileUp className="w-4 h-4" />
          Verify Plan Against Latest Rules
        </button>
      </div>

      {/* Category Filter Pills */}
      <div className="flex items-center gap-2 overflow-x-auto pb-1">
        {categories.map((cat) => (
          <button
            key={cat}
            type="button"
            onClick={() => setSelectedCat(cat)}
            className={`px-3.5 py-1.5 rounded-full text-xs font-bold whitespace-nowrap border transition ${
              selectedCat === cat
                ? 'bg-civic-800 text-white border-civic-800 shadow-sm'
                : 'bg-white text-civic-900 border-borderwarm hover:bg-civic-50'
            }`}
          >
            {cat === 'ALL' ? 'All Updates' : cat}
          </button>
        ))}
      </div>

      {/* Main Way2News-Style Split Reader: Left 7 Cols Flip Card + Right 5 Cols Daily Queue */}
      {loading ? (
        <div className="gov-card p-12 text-center text-sm text-muted">Loading official regulatory news feed...</div>
      ) : !current ? (
        <div className="gov-card p-12 text-center text-sm text-muted">No updates found in this category.</div>
      ) : (
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
          {/* Centerpiece Way2News Short-Card */}
          <article className="lg:col-span-7 gov-card overflow-hidden shadow-md border-2 border-civic-800/20">
            {/* Visual Banner */}
            <div className="relative h-60 sm:h-68 bg-civic-900 overflow-hidden">
              <img
                src={current.image_url}
                alt={current.headline}
                className="w-full h-full object-cover"
              />
              <div className="absolute inset-0 bg-gradient-to-t from-[#10231A] via-black/30 to-black/15" />

              <div className="absolute top-3.5 left-4 right-4 flex flex-wrap items-center justify-between gap-2">
                <div className="flex items-center gap-2">
                  <span className="px-3 py-1 rounded-full bg-amber-600 text-white text-xs font-bold shadow">
                    {current.category}
                  </span>
                  {current.is_live_gazette && (
                    <span className="px-2.5 py-1 rounded-full bg-emerald-700 text-white text-[11px] font-bold shadow">
                      LIVE e-GAZETTE SYNC
                    </span>
                  )}
                </div>
                <span className="px-3 py-1 rounded-full bg-black/70 text-white font-mono text-xs font-semibold">
                  Story {currentIdx + 1} / {items.length} &bull; {current.word_count} Words
                </span>
              </div>

              <div className="absolute bottom-3.5 left-4 right-4 flex flex-wrap items-center justify-between gap-2 text-xs text-[#E4F0E8]">
                <span className="inline-flex items-center gap-1.5 font-semibold">
                  <MapPin className="w-3.5 h-3.5 text-amber-400" />
                  {current.location_tag}
                </span>
                <span className="inline-flex items-center gap-1.5 font-mono text-amber-300">
                  <Calendar className="w-3.5 h-3.5" />
                  {current.published_date}
                </span>
              </div>
            </div>

            {/* Crisp 60-100 Word Story Body */}
            <div className="p-6 sm:p-7 space-y-4 bg-white">
              <div className="flex flex-wrap items-center justify-between gap-2 text-xs">
                <span className="font-bold text-civic-800 uppercase tracking-wide">
                  {current.department}
                </span>
                <span className="font-mono text-[11.5px] font-semibold px-2.5 py-0.5 rounded bg-civic-50 border border-borderwarm text-civic-900">
                  Ref: {current.go_ref}
                </span>
              </div>

              <h2 className="font-serif text-2xl font-bold text-civic-900 leading-snug">
                {current.headline}
              </h2>

              <p className="text-[15px] text-ink leading-relaxed text-justify">
                {current.summary}
              </p>

              {/* Citizen & Applicant Actionable Takeaway Box */}
              <div className="p-3.5 rounded-xl bg-[#F1F6F2] border border-[#BFD8C5] flex items-start gap-2.5">
                <ShieldCheck className="w-4 h-4 text-civic-800 shrink-0 mt-0.5" />
                <div className="text-xs text-civic-900 leading-relaxed">
                  <strong>What This Means for Applicants:</strong> {current.impact_takeaway}
                  {current.pdf_url && (
                    <a
                      href={current.pdf_url}
                      target="_blank"
                      rel="noreferrer"
                      className="ml-2 font-bold text-amber-800 underline inline-flex items-center gap-1"
                    >
                      View Official Signed G.O. PDF <ExternalLink className="w-3 h-3" />
                    </a>
                  )}
                </div>
              </div>
            </div>

            {/* Prominent Previous / Next Story Navigation Bar */}
            <div className="px-6 py-4 bg-[#FAF8F1] border-t border-borderwarm flex items-center justify-between gap-3">
              <button
                type="button"
                onClick={() => setCurrentIdx((prev) => (prev - 1 + items.length) % items.length)}
                className="btn-outline-civic px-4 py-2.5 text-xs sm:text-sm inline-flex items-center gap-1.5"
              >
                <ChevronLeft className="w-4 h-4" />
                Previous Story
              </button>

              <span className="text-xs text-muted font-medium hidden sm:inline-flex items-center gap-1.5">
                <BookOpen className="w-3.5 h-3.5 text-civic-700" />
                ~25 sec read ({current.word_count} words)
              </span>

              <button
                type="button"
                onClick={() => setCurrentIdx((prev) => (prev + 1) % items.length)}
                className="px-5 py-2.5 rounded-lg bg-amber-600 hover:bg-amber-700 text-white font-bold text-xs sm:text-sm inline-flex items-center gap-1.5 shadow-sm transition"
              >
                Next Story
                <ChevronRight className="w-4 h-4" />
              </button>
            </div>
          </article>

          {/* Right 5 Cols: All Headlines Playlist */}
          <aside className="lg:col-span-5 gov-card overflow-hidden">
            <div className="px-5 py-3.5 bg-civic-900 text-white flex items-center justify-between">
              <span className="text-xs font-bold uppercase tracking-wider flex items-center gap-2">
                <Newspaper className="w-4 h-4 text-amber-400" />
                Daily Regulatory Bulletin ({items.length})
              </span>
              <span className="text-[11px] text-[#C5DBD0]">Click to read</span>
            </div>

            <div className="divide-y divide-borderwarm max-h-[560px] overflow-y-auto">
              {items.map((st, idx) => {
                const active = idx === currentIdx;
                return (
                  <button
                    key={st.id}
                    type="button"
                    onClick={() => setCurrentIdx(idx)}
                    className={`w-full text-left px-4 py-3.5 transition flex items-start gap-3 ${
                      active ? 'bg-amber-50/90 border-l-4 border-l-amber-600' : 'hover:bg-civic-50/60'
                    }`}
                  >
                    <span
                      className={`w-6 h-6 rounded-full font-mono text-xs font-bold flex items-center justify-center shrink-0 mt-0.5 ${
                        active ? 'bg-amber-600 text-white' : 'bg-civic-100 text-civic-800'
                      }`}
                    >
                      {idx + 1}
                    </span>
                    <div className="space-y-1 flex-1">
                      <div className="flex items-center justify-between gap-2 text-[10.5px]">
                        <span className="font-bold text-civic-800">{st.category}</span>
                        <span className="font-mono text-muted">{st.word_count}w &bull; {st.published_date}</span>
                      </div>
                      <p className={`text-xs font-bold leading-snug ${active ? 'text-amber-900' : 'text-ink'}`}>
                        {st.headline}
                      </p>
                      <p className="text-[11px] font-mono text-muted truncate">{st.go_ref}</p>
                    </div>
                  </button>
                );
              })}
            </div>

            <div className="p-4 bg-[#FAF8F1] border-t border-borderwarm flex items-center justify-between">
              <a
                href={GAZETTE_URL}
                target="_blank"
                rel="noreferrer"
                className="text-xs font-bold text-civic-800 hover:text-amber-700 inline-flex items-center gap-1"
              >
                Open Telangana MA&amp;UD e-Gazette Repository <ArrowRight className="w-3.5 h-3.5" />
              </a>
            </div>
          </aside>
        </div>
      )}
    </div>
  );
};
