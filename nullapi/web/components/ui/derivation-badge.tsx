import { cn } from '../../lib/utils';

export type DerivationStatus = 'derived' | 'phenomenological' | 'illustrative' | 'exploratory' | 'consistency-check';

interface DerivationBadgeProps {
  status: DerivationStatus;
  className?: string;
}

const config: Record<DerivationStatus, { label: string; title: string; colors: string }> = {
  derived: {
    label: 'Derived',
    title: 'Formula computed from BRT equations',
    colors: 'bg-emerald-500/20 text-emerald-400 border-emerald-500/30',
  },
  phenomenological: {
    label: 'Phenomenological',
    title: 'Uses free parameters not derived from LQG',
    colors: 'bg-amber-500/20 text-amber-400 border-amber-500/30',
  },
  illustrative: {
    label: 'Illustrative',
    title: 'Conceptual model — not a BRT prediction',
    colors: 'bg-rose-500/20 text-rose-400 border-rose-500/30',
  },
  exploratory: {
    label: 'Exploratory',
    title: 'Statistical census — structure discovered, not yet derived',
    colors: 'bg-violet-500/20 text-violet-400 border-violet-500/30',
  },
  'consistency-check': {
    label: 'Consistency Check',
    title: 'ΔS → 0 recovers standard physics — not a BRT prediction',
    colors: 'bg-sky-500/20 text-sky-400 border-sky-500/30',
  },
};

export function DerivationBadge({ status, className }: DerivationBadgeProps) {
  const { label, title, colors } = config[status];
  return (
    <span
      title={title}
      className={cn(
        'inline-flex items-center rounded-md border px-2 py-0.5 text-xs font-semibold',
        colors,
        className,
      )}
    >
      {label}
    </span>
  );
}
