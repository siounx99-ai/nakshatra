import { useEffect, useRef, useState } from 'react';
import { MapPin, Search } from 'lucide-react';
import { CITIES, type CityPreset } from '../types';

interface CityPickerProps {
  value: string;
  onSelect: (city: CityPreset) => void;
  className?: string;
}

export function CityPicker({ value, onSelect, className = '' }: CityPickerProps) {
  const [open, setOpen] = useState(false);
  const [query, setQuery] = useState('');
  const wrapRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const onDocClick = (e: MouseEvent) => {
      if (wrapRef.current && !wrapRef.current.contains(e.target as Node)) {
        setOpen(false);
      }
    };
    document.addEventListener('mousedown', onDocClick);
    return () => document.removeEventListener('mousedown', onDocClick);
  }, []);

  const filtered = query.trim()
    ? CITIES.filter((c) => c.label.toLowerCase().includes(query.trim().toLowerCase()))
    : CITIES;

  return (
    <div ref={wrapRef} className={`relative ${className}`}>
      <button
        type="button"
        onClick={() => {
          setOpen(!open);
          setQuery('');
        }}
        className="w-full px-3 py-2 rounded-xl cosmic-card-alt outline-none flex items-center justify-between gap-1.5 text-left"
      >
        <span className="truncate flex items-center gap-1.5">
          <MapPin className="w-3.5 h-3.5 text-[var(--accent-gold)] shrink-0" />
          <span className="truncate">{value || 'Chennai'}</span>
        </span>
        <span className="text-[10px] text-[var(--text-muted)]">▾</span>
      </button>

      {open && (
        <div className="absolute left-0 right-0 mt-1 z-50 rounded-xl cosmic-card border border-[var(--accent-gold)]/40 shadow-2xl overflow-hidden">
          <div className="p-1.5 border-b border-[var(--text-primary)]/10 flex items-center gap-1.5 bg-[var(--bg-primary)]">
            <Search className="w-3.5 h-3.5 text-[var(--text-muted)] shrink-0" />
            <input
              autoFocus
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Search city..."
              className="w-full bg-transparent text-xs outline-none text-[var(--text-primary)]"
            />
          </div>
          <div className="max-h-48 overflow-y-auto divide-y divide-[var(--text-primary)]/5 bg-[var(--bg-primary)]">
            {filtered.length === 0 ? (
              <p className="p-2.5 text-[11px] text-[var(--text-muted)] text-center">No matching city</p>
            ) : (
              filtered.map((c) => (
                <button
                  key={c.label}
                  type="button"
                  onClick={() => {
                    onSelect(c);
                    setOpen(false);
                  }}
                  className={`w-full px-3 py-2 text-left text-xs flex items-center justify-between hover:bg-[#D4AF37]/15 transition ${
                    c.label === value ? 'text-[var(--accent-gold)] font-bold bg-[#D4AF37]/10' : 'text-[var(--text-primary)]'
                  }`}
                >
                  <span>{c.label}</span>
                  <span className="text-[10px] text-[var(--text-muted)]">
                    UTC{c.tz >= 0 ? `+${c.tz}` : c.tz}
                  </span>
                </button>
              ))
            )}
          </div>
        </div>
      )}
    </div>
  );
}
