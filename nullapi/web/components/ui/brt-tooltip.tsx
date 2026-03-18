/**
 * Dark-themed Recharts tooltip matching the BRT Explorer slate palette.
 * Use as: <Tooltip content={<BRTTooltip />} />
 */
export function BRTTooltip({ active, payload, label }: {
  active?: boolean;
  payload?: Array<{ dataKey?: string | number; name?: string; value?: number | string; color?: string }>;
  label?: string | number;
}) {
  if (!active || !payload?.length) return null;

  return (
    <div className="bg-slate-900 border border-slate-700 rounded-lg px-3 py-2 shadow-xl text-xs">
      {label !== undefined && label !== '' && (
        <p className="text-slate-300 font-medium mb-1">{label}</p>
      )}
      {payload.map((entry, i) => (
        <p key={entry.dataKey ?? i} className="flex items-center gap-2">
          <span
            className="inline-block w-2.5 h-2.5 rounded-sm"
            style={{ backgroundColor: entry.color }}
          />
          <span className="text-slate-400">{entry.name}:</span>
          <span className="font-mono text-slate-100">
            {typeof entry.value === 'number'
              ? Math.abs(entry.value) < 0.01 || Math.abs(entry.value) >= 1e6
                ? entry.value.toExponential(3)
                : entry.value.toFixed(4)
              : entry.value}
          </span>
        </p>
      ))}
    </div>
  );
}
