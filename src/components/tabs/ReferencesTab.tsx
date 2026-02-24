import { useState, useEffect } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Button } from '../ui/button';
import { dataSources, type DataSource } from '../../data/sources';
import { checkAPIHealth } from '../../data/api';

export default function ReferencesTab() {
  const [apiOnline, setApiOnline] = useState<boolean | null>(null);

  useEffect(() => {
    checkAPIHealth().then(setApiOnline);
  }, []);

  const grouped: Record<string, DataSource[]> = {
    'Observational Data': Object.values(dataSources).filter(s => s.dataType === 'observational'),
    'Theoretical Models': Object.values(dataSources).filter(s => s.dataType === 'theoretical'),
    'Derived / Reference': Object.values(dataSources).filter(s => s.dataType === 'derived' || s.dataType === 'reference'),
  };

  const typeColors: Record<string, string> = {
    observational: 'bg-emerald-500/20 text-emerald-400 border-emerald-500/30',
    theoretical: 'bg-indigo-500/20 text-indigo-400 border-indigo-500/30',
    derived: 'bg-amber-500/20 text-amber-400 border-amber-500/30',
    reference: 'bg-slate-500/20 text-slate-400 border-slate-500/30',
  };

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <CardTitle className="text-xl">Data Sources &amp; References</CardTitle>
              <Badge variant="secondary">Provenance</Badge>
            </div>
            <div className="flex items-center gap-2 text-sm">
              <span className="text-slate-400">API Status:</span>
              {apiOnline === null ? (
                <span className="text-slate-500">Checking...</span>
              ) : apiOnline ? (
                <span className="flex items-center gap-1.5 text-emerald-400">
                  <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
                  Online
                </span>
              ) : (
                <span className="flex items-center gap-1.5 text-slate-500">
                  <span className="w-2 h-2 rounded-full bg-slate-500" />
                  Offline (using cached data)
                </span>
              )}
              <Button
                variant="outline"
                size="sm"
                className="ml-2"
                onClick={() => { setApiOnline(null); checkAPIHealth().then(setApiOnline); }}
              >
                Refresh
              </Button>
            </div>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">
            Every dataset in this application is sourced from published, peer-reviewed observations or
            well-established theoretical frameworks. BRT model predictions are clearly distinguished from
            observational data throughout. Below is the complete registry of data sources with full citations.
          </p>
        </CardContent>
      </Card>

      {Object.entries(grouped).map(([groupName, sources]) => (
        sources.length > 0 && (
          <Card key={groupName} className="bg-slate-900 border-slate-700">
            <CardHeader>
              <CardTitle className="text-base">{groupName}</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="space-y-4">
                {sources.map(source => (
                  <div key={source.id} className="p-4 bg-slate-800/50 rounded-lg border border-slate-700">
                    <div className="flex items-start justify-between gap-3 mb-2">
                      <div className="flex items-center gap-2">
                        <h4 className="font-semibold text-slate-200">{source.name}</h4>
                        <span
                          className={`inline-flex items-center px-1.5 py-0.5 rounded border text-[10px] font-medium ${typeColors[source.dataType]}`}
                        >
                          {source.dataType}
                        </span>
                      </div>
                      <div className="flex items-center gap-1.5 shrink-0">
                        {source.hasLiveAPI ? (
                          <span className="flex items-center gap-1 text-xs text-emerald-400">
                            <span className="w-1.5 h-1.5 rounded-full bg-emerald-400" />
                            Live API
                          </span>
                        ) : (
                          <span className="flex items-center gap-1 text-xs text-slate-500">
                            <span className="w-1.5 h-1.5 rounded-full bg-slate-500" />
                            Static
                          </span>
                        )}
                      </div>
                    </div>
                    <p className="text-sm text-slate-400 mb-2">{source.description}</p>
                    <div className="text-xs space-y-1">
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
                      {source.apiEndpoint && (
                        <div>
                          <span className="text-slate-500">API Endpoint: </span>
                          <code className="text-amber-400 bg-slate-800 px-1.5 py-0.5 rounded text-[11px]">
                            {source.apiEndpoint}
                          </code>
                        </div>
                      )}
                    </div>
                  </div>
                ))}
              </div>
            </CardContent>
          </Card>
        )
      ))}

      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">How Data Is Used</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm">
            <div className="p-3 bg-slate-800/50 rounded-lg border border-slate-700">
              <h5 className="font-medium text-emerald-400 mb-1">Observational Data (green)</h5>
              <p className="text-slate-400 text-xs">
                Direct measurements from instruments. Scatter points on charts. Source: SPARC, NICER, ALICE, JWST, Planck, NIST.
              </p>
            </div>
            <div className="p-3 bg-slate-800/50 rounded-lg border border-slate-700">
              <h5 className="font-medium text-indigo-400 mb-1">BRT Model (indigo)</h5>
              <p className="text-slate-400 text-xs">
                Solid lines on charts. Computed from BRT primitives (R, C, &Delta;S) using user-adjustable parameters.
              </p>
            </div>
            <div className="p-3 bg-slate-800/50 rounded-lg border border-slate-700">
              <h5 className="font-medium text-amber-400 mb-1">Derived Values (amber)</h5>
              <p className="text-slate-400 text-xs">
                Computed from observational data (e.g., g_obs from v_obs and r). Not direct measurements.
              </p>
            </div>
            <div className="p-3 bg-slate-800/50 rounded-lg border border-slate-700">
              <h5 className="font-medium text-slate-400 mb-1">Reference Values (gray)</h5>
              <p className="text-slate-400 text-xs">
                Published constants and parameters used as baselines (e.g., Planck 2018 &Lambda;CDM parameters).
              </p>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
