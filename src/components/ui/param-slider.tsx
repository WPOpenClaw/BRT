import { Slider } from './slider';

interface ParamSliderProps {
  label: string;
  value: number;
  min: number;
  max: number;
  step: number;
  description?: string;
  format?: (v: number) => string;
  onChange: (v: number) => void;
}

export function ParamSlider({ label, value, min, max, step, description, format, onChange }: ParamSliderProps) {
  const fmt = format || ((v: number) => v.toString());
  return (
    <div className="space-y-1.5">
      <div className="flex justify-between text-xs">
        <span className="text-slate-400">{label}</span>
        <span className="font-mono text-slate-300">{fmt(value)}</span>
      </div>
      <Slider
        min={min}
        max={max}
        step={step}
        value={[value]}
        onValueChange={([v]) => onChange(v)}
      />
      {description && (
        <p className="text-[10px] text-slate-500">{description}</p>
      )}
    </div>
  );
}
