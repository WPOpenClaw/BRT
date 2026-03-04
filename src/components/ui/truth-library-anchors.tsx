import { useState } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from './card';
import { Badge } from './badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from './table';
import { DerivationBadge } from './derivation-badge';
import truthLibraryFallback from '../../data/python-results/truth-library.json';
import { usePipelineResult } from '../../hooks/usePipelineResult';

interface TruthLibraryAnchorsProps {
  /** Domain IDs to show (e.g., ['molecular_biology', 'enzyme_kinetics']) */
  domainIds: string[];
  /** Section title */
  title?: string;
  /** Description text */
  description?: string;
}

function formatValue(v: unknown): string {
  if (typeof v !== 'number') return String(v);
  if (Math.abs(v) < 0.001 || Math.abs(v) > 1e6) return v.toExponential(3);
  if (Number.isInteger(v)) return v.toString();
  return v.toPrecision(5);
}

export function TruthLibraryAnchors({ domainIds, title, description }: TruthLibraryAnchorsProps) {
  const [expanded, setExpanded] = useState(false);
  const { data } = usePipelineResult('truth-library', truthLibraryFallback);
  const domains = (data as typeof truthLibraryFallback).domains
    .filter(d => domainIds.includes(d.id));

  if (domains.length === 0) return null;

  const totalAnchors = domains.reduce((s, d) => s + d.anchors.length, 0);

  return (
    <Card className="bg-slate-900 border-emerald-800/50">
      <CardHeader>
        <button
          onClick={() => setExpanded(!expanded)}
          className="flex items-center justify-between w-full text-left"
        >
          <div className="flex items-center gap-3">
            <CardTitle className="text-base text-emerald-300">
              {title || 'Truth Library Anchors'}
            </CardTitle>
            <DerivationBadge status="derived" />
          </div>
          <span className="text-slate-500 text-sm">
            {expanded ? '▼' : '▶'} {totalAnchors} verified constants
          </span>
        </button>
        {description && (
          <p className="text-xs text-slate-500 mt-1">{description}</p>
        )}
      </CardHeader>
      {expanded && (
        <CardContent>
          {domains.map(domain => (
            <div key={domain.id} className="mb-4 last:mb-0">
              <h4 className="text-sm font-medium text-slate-300 mb-2">
                {domain.name}
                <Badge variant="outline" className="ml-2 text-xs text-green-400 border-green-800">
                  {domain.passed}/{domain.checks}
                </Badge>
              </h4>
              <Table>
                <TableHeader>
                  <TableRow>
                    <TableHead className="text-slate-400 text-xs">Claim</TableHead>
                    <TableHead className="text-slate-400 text-xs text-right">Value</TableHead>
                    <TableHead className="text-slate-400 text-xs">Verification</TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  {domain.anchors.map((a, i) => (
                    <TableRow key={i}>
                      <TableCell className="text-sm text-slate-300">{a.claim}</TableCell>
                      <TableCell className="text-sm font-mono text-slate-300 text-right">
                        {formatValue(a.computed)}
                      </TableCell>
                      <TableCell className="text-xs text-green-400">{a.delta}</TableCell>
                    </TableRow>
                  ))}
                </TableBody>
              </Table>
            </div>
          ))}
        </CardContent>
      )}
    </Card>
  );
}
