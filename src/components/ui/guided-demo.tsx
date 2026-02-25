import type { ReactNode } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from './card';
import { Button } from './button';
import { Sliders, RotateCcw } from 'lucide-react';

interface GuidedDemoProps {
  children: ReactNode;
  onLoadExample: () => void;
  onReset?: () => void;
}

export function GuidedDemo({ children, onLoadExample, onReset }: GuidedDemoProps) {
  return (
    <Card className="bg-slate-800/50 border-slate-700">
      <CardHeader className="pb-3">
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-2">
            <Sliders size={18} className="text-indigo-400" />
            <CardTitle className="text-base">Guided Demo</CardTitle>
          </div>
          <div className="flex gap-2">
            {onReset && (
              <Button variant="outline" size="sm" className="text-xs h-7 text-slate-400" onClick={onReset}>
                <RotateCcw size={12} className="mr-1" />
                Reset
              </Button>
            )}
            <Button variant="outline" size="sm" className="text-xs h-7" onClick={onLoadExample}>
              Load Example
            </Button>
          </div>
        </div>
      </CardHeader>
      <CardContent>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
          {children}
        </div>
      </CardContent>
    </Card>
  );
}
