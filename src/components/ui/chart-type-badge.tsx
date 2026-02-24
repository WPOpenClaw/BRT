type ChartType = 'observational' | 'model' | 'derived';

const config: Record<ChartType, { label: string; color: string; bg: string; border: string }> = {
  observational: { label: 'Observational', color: 'text-emerald-400', bg: 'bg-emerald-900/30', border: 'border-emerald-700/50' },
  model: { label: 'BRT Model', color: 'text-indigo-400', bg: 'bg-indigo-900/30', border: 'border-indigo-700/50' },
  derived: { label: 'Derived', color: 'text-amber-400', bg: 'bg-amber-900/30', border: 'border-amber-700/50' },
};

export function ChartTypeBadge({ type }: { type: ChartType }) {
  const c = config[type];
  return (
    <span className={`inline-flex items-center text-[10px] font-medium px-1.5 py-0.5 rounded border ${c.color} ${c.bg} ${c.border}`}>
      {c.label}
    </span>
  );
}
