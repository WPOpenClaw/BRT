import { useState } from 'react';
import { Slider } from './ui/slider';
import { Button } from './ui/button';
import { ChevronLeft, ChevronRight, RotateCcw } from 'lucide-react';
import { useParameters, globalParamDefs, tabParamDefs, type ParamDef } from '../contexts/ParameterContext';

interface ParameterSidebarProps {
  activeTab: string;
}

function ParamSlider({ def, value, onChange }: { def: ParamDef; value: number; onChange: (v: number) => void }) {
  const fmt = def.format || ((v: number) => v.toString());
  return (
    <div className="space-y-1.5">
      <div className="flex justify-between text-xs">
        <span className="text-slate-400">{def.label}</span>
        <span className="font-mono text-slate-300">{fmt(value)}</span>
      </div>
      <Slider
        min={def.min}
        max={def.max}
        step={def.step}
        value={[value]}
        onValueChange={([v]) => onChange(v)}
      />
      {def.description && (
        <p className="text-[10px] text-slate-500">{def.description}</p>
      )}
    </div>
  );
}

export default function ParameterSidebar({ activeTab }: ParameterSidebarProps) {
  const { params, setParam, resetAll, loadExample } = useParameters();
  const [collapsed, setCollapsed] = useState(false);

  const tabDefs = tabParamDefs[activeTab] || [];
  const hasTabParams = tabDefs.length > 0;

  if (collapsed) {
    return (
      <div className="w-10 bg-slate-900 border-r border-slate-800 flex flex-col items-center py-4 shrink-0">
        <button
          onClick={() => setCollapsed(false)}
          className="p-1.5 rounded-lg hover:bg-slate-800 text-slate-400 hover:text-slate-200 transition-colors"
          title="Expand sidebar"
        >
          <ChevronRight size={16} />
        </button>
      </div>
    );
  }

  return (
    <div className="w-[280px] bg-slate-900 border-r border-slate-800 shrink-0 flex flex-col overflow-hidden">
      {/* Header */}
      <div className="flex items-center justify-between px-4 py-3 border-b border-slate-800">
        <h3 className="text-sm font-semibold text-slate-200">Parameters</h3>
        <button
          onClick={() => setCollapsed(true)}
          className="p-1 rounded hover:bg-slate-800 text-slate-400 hover:text-slate-200 transition-colors"
          title="Collapse sidebar"
        >
          <ChevronLeft size={14} />
        </button>
      </div>

      <div className="flex-1 overflow-y-auto px-4 py-3 space-y-6">
        {/* Global Parameters */}
        <div>
          <h4 className="text-[11px] font-semibold text-slate-500 uppercase tracking-wider mb-3">
            Global Parameters
          </h4>
          <div className="space-y-4">
            {globalParamDefs.map(def => (
              <ParamSlider
                key={def.key}
                def={def}
                value={params[def.key]}
                onChange={(v) => setParam(def.key, v)}
              />
            ))}
          </div>
        </div>

        {/* Tab-specific Parameters */}
        {hasTabParams && (
          <div>
            <h4 className="text-[11px] font-semibold text-slate-500 uppercase tracking-wider mb-3">
              Tab Parameters
            </h4>
            <div className="space-y-4">
              {tabDefs.map(def => (
                <ParamSlider
                  key={def.key}
                  def={def}
                  value={params[def.key]}
                  onChange={(v) => setParam(def.key, v)}
                />
              ))}
            </div>
          </div>
        )}
      </div>

      {/* Actions */}
      <div className="px-4 py-3 border-t border-slate-800 space-y-2">
        <Button
          variant="outline"
          size="sm"
          className="w-full text-xs"
          onClick={() => loadExample(activeTab)}
        >
          Load Example
        </Button>
        <Button
          variant="outline"
          size="sm"
          className="w-full text-xs text-slate-400"
          onClick={resetAll}
        >
          <RotateCcw size={12} className="mr-1.5" />
          Reset All Defaults
        </Button>
      </div>
    </div>
  );
}
