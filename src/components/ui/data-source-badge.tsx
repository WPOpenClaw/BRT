import { useState, useRef, useEffect } from 'react';
import { Info } from 'lucide-react';
import { getSource } from '../../data/sources';

interface DataSourceBadgeProps {
  sourceId: string;
  className?: string;
}

export function DataSourceBadge({ sourceId, className = '' }: DataSourceBadgeProps) {
  const [open, setOpen] = useState(false);
  const ref = useRef<HTMLDivElement>(null);
  const source = getSource(sourceId);

  useEffect(() => {
    function handleClickOutside(e: MouseEvent) {
      if (ref.current && !ref.current.contains(e.target as Node)) {
        setOpen(false);
      }
    }
    if (open) document.addEventListener('mousedown', handleClickOutside);
    return () => document.removeEventListener('mousedown', handleClickOutside);
  }, [open]);

  if (!source) return null;

  const typeColors: Record<string, string> = {
    observational: 'bg-emerald-500/20 text-emerald-400 border-emerald-500/30',
    theoretical: 'bg-indigo-500/20 text-indigo-400 border-indigo-500/30',
    derived: 'bg-amber-500/20 text-amber-400 border-amber-500/30',
    reference: 'bg-slate-500/20 text-slate-400 border-slate-500/30',
  };

  const typeLabels: Record<string, string> = {
    observational: 'Observational Data',
    theoretical: 'Theoretical Model',
    derived: 'Derived',
    reference: 'Reference Values',
  };

  return (
    <div className={`relative inline-flex ${className}`} ref={ref}>
      <button
        onClick={() => setOpen(!open)}
        onMouseEnter={() => setOpen(true)}
        className="inline-flex items-center gap-1 text-[10px] text-slate-500 hover:text-slate-300 transition-colors cursor-pointer"
        title={`Data source: ${source.shortName}`}
      >
        <Info size={12} />
        <span>{source.shortName}</span>
      </button>

      {open && (
        <div className="absolute top-full left-0 mt-1 z-50 w-80 bg-slate-800 border border-slate-600 rounded-lg shadow-xl p-3 text-xs">
          <div className="flex items-start justify-between gap-2 mb-2">
            <h4 className="font-semibold text-slate-200 text-sm">{source.name}</h4>
            <span
              className={`inline-flex items-center px-1.5 py-0.5 rounded border text-[10px] font-medium whitespace-nowrap ${typeColors[source.dataType]}`}
            >
              {typeLabels[source.dataType]}
            </span>
          </div>

          <p className="text-slate-400 mb-2 leading-relaxed">{source.description}</p>

          <div className="space-y-1">
            <div>
              <span className="text-slate-500">Citation: </span>
              <span className="text-slate-300">{source.citation}</span>
            </div>
            {source.url && (
              <div>
                <span className="text-slate-500">URL: </span>
                <a
                  href={source.url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="text-indigo-400 hover:text-indigo-300 underline"
                >
                  {source.url}
                </a>
              </div>
            )}
            <div className="flex items-center gap-1">
              <span className="text-slate-500">Live API: </span>
              {source.hasLiveAPI ? (
                <span className="flex items-center gap-1 text-emerald-400">
                  <span className="w-1.5 h-1.5 rounded-full bg-emerald-400" />
                  Connected
                </span>
              ) : (
                <span className="flex items-center gap-1 text-slate-500">
                  <span className="w-1.5 h-1.5 rounded-full bg-slate-500" />
                  Static reference
                </span>
              )}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
