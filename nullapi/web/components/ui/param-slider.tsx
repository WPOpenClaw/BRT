import { Slider } from './slider';

interface ConstrainedRange {
  min: number;
  max: number;
  label: string;
}

interface ParamSliderProps {
  label: string;
  value: number;
  min: number;
  max: number;
  step: number;
  description?: string;
  format?: (v: number) => string;
  onChange: (v: number) => void;
  constrainedRange?: ConstrainedRange;
}

export function ParamSlider({ label, value, min, max, step, description, format, onChange, constrainedRange }: ParamSliderProps) {
  const fmt = format || ((v: number) => v.toString());
  const range = max - min;

  return (
    <div className="space-y-2">
      <div className="flex justify-between text-sm">
        <span className="text-slate-400">{label}</span>
        <span className="font-mono text-slate-300">{fmt(value)}</span>
      </div>
      <div className="relative">
        {constrainedRange && range > 0 && (
          <div
            className="absolute top-1/2 -translate-y-1/2 h-1.5 rounded-full bg-indigo-500/30 pointer-events-none z-0"
            title={constrainedRange.label}
            style={{
              left: `${((constrainedRange.min - min) / range) * 100}%`,
              width: `${((constrainedRange.max - constrainedRange.min) / range) * 100}%`,
            }}
          />
        )}
        <Slider
          min={min}
          max={max}
          step={step}
          value={[value]}
          onValueChange={([v]) => onChange(v)}
        />
      </div>
      {constrainedRange && (
        <p className="text-xs text-indigo-400/60">{constrainedRange.label}: [{fmt(constrainedRange.min)}, {fmt(constrainedRange.max)}]</p>
      )}
      {description && (
        <p className="text-xs text-slate-500">{description}</p>
      )}
    </div>
  );
}
