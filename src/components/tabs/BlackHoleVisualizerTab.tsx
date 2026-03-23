import { useState, useRef, useMemo } from 'react';
import { Canvas, useFrame } from '@react-three/fiber';
import { OrbitControls, Text, Billboard } from '@react-three/drei';
import * as THREE from 'three';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Slider } from '../ui/slider';
import { ChartTypeBadge } from '../ui/chart-type-badge';
import { DerivationBadge } from '../ui/derivation-badge';
import { useParameters } from '../../contexts/ParameterContext';
import { GuidedDemo } from '../ui/guided-demo';
import { ParamSlider } from '../ui/param-slider';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer,
  ReferenceLine,
} from 'recharts';

// ── BRT Black Hole Physics ──────────────────────────────────────
// σ(r) = σ_max · (R_s / r) for r > R_core
// ΔS = tanh(σ)  — bounded, |ΔS| < 1 always
// g_tt = 1 - tanh(|σ|)  > 0 always — NO singularity
// Ω(σ) = cosh(σ)  — conformal factor
// Curvature ∝ sech²(σ) — localized at transition zone

const SIGMA_STAR = Math.atanh(0.800); // 1.0986 — emergence threshold

// ── Radial Shell: renders a colored sphere layer ────────────────
function RadialShell({ radius, color, opacity, wireframe = false }: {
  radius: number; color: THREE.Color; opacity: number; wireframe?: boolean;
}) {
  const meshRef = useRef<THREE.Mesh>(null);
  useFrame((_, dt) => {
    if (meshRef.current) meshRef.current.rotation.y += dt * 0.02;
  });
  return (
    <mesh ref={meshRef}>
      <sphereGeometry args={[radius, 64, 64]} />
      <meshStandardMaterial
        color={color}
        transparent
        opacity={opacity}
        side={wireframe ? THREE.FrontSide : THREE.DoubleSide}
        wireframe={wireframe}
      />
    </mesh>
  );
}

// ── Coherent Core: bright interior, information-preserving ──────
function CoherentCore({ radius, sigma }: { radius: number; sigma: number }) {
  const meshRef = useRef<THREE.Mesh>(null);
  const glowRef = useRef<THREE.Mesh>(null);
  const deltaS = Math.tanh(sigma);
  const intensity = Math.min(deltaS / 0.8, 1);

  useFrame((_, dt) => {
    if (meshRef.current) {
      meshRef.current.rotation.y += dt * 0.15;
      meshRef.current.rotation.z += dt * 0.05;
    }
    if (glowRef.current) {
      const scale = 1 + Math.sin(Date.now() * 0.002) * 0.03;
      glowRef.current.scale.setScalar(scale);
    }
  });

  return (
    <group>
      <mesh ref={glowRef}>
        <sphereGeometry args={[radius * 1.4, 32, 32]} />
        <meshStandardMaterial color="#60a5fa" transparent opacity={0.12 * intensity} side={THREE.BackSide} />
      </mesh>
      <mesh ref={meshRef}>
        <sphereGeometry args={[radius, 48, 48]} />
        <meshStandardMaterial
          color={new THREE.Color(0.2 + intensity * 0.4, 0.4 + intensity * 0.4, 1.0)}
          emissive={new THREE.Color(0.05, 0.15 * intensity, 0.4 * intensity)}
          emissiveIntensity={intensity * 2.5}
          metalness={0.6}
          roughness={0.2}
        />
      </mesh>
    </group>
  );
}

// ── Slice Plane ─────────────────────────────────────────────────
function SlicePlane({ visible, position }: { visible: boolean; position: number }) {
  if (!visible) return null;
  return (
    <mesh position={[0, 0, position]}>
      <planeGeometry args={[8, 8]} />
      <meshStandardMaterial color="#f59e0b" transparent opacity={0.08} side={THREE.DoubleSide} />
    </mesh>
  );
}

// ── Zone Labels ─────────────────────────────────────────────────
function ZoneLabels({ sigmaMax }: { sigmaMax: number }) {
  const zones = useMemo(() => [
    { pos: [0, 0, 0] as [number, number, number], label: 'Core\nΔS→0.995\nNo Singularity', color: '#60a5fa' },
    { pos: [1.8, 1.2, 0] as [number, number, number], label: 'Transition\nσ* = 1.099', color: '#facc15' },
    { pos: [2.8, -0.5, 0] as [number, number, number], label: 'Event Horizon\nΔS → 0.95', color: '#f97316' },
  ], []);

  return (
    <>
      {zones.map((z, i) => (
        <Billboard key={i} follow lockX={false} lockY={false} lockZ={false}>
          <Text position={z.pos} fontSize={0.15} color={z.color} anchorX="center" textAlign="center">
            {z.label}
          </Text>
        </Billboard>
      ))}
    </>
  );
}

// ── Main Component ──────────────────────────────────────────────
export default function BlackHoleVisualizerTab() {
  const { params, setParam, loadExample } = useParameters();
  const coreDensity = params.coreDensity;
  const deltaSaturation = params.deltaSaturation;
  const [showSlice, setShowSlice] = useState(false);
  const [slicePos, setSlicePos] = useState(0);

  // BRT radial field: σ(r) = σ_max · (1/r - 1/r_∞) — Schwarzschild-like bounded profile
  // σ_max = atanh(ΔS_sat) — maps slider saturation to field strength
  // At r→∞: σ→0, ΔS→0, g_tt→1 (flat space)
  // At r→0: σ→σ_max/r, ΔS→tanh(σ) < 1 (bounded, no singularity)
  const sigmaMax = Math.atanh(deltaSaturation) * coreDensity;
  const rInf = 3.0; // outer boundary in units of R_s

  // Radial σ profile: σ(r) = σ_max · (1/r - 1/r_∞), clamped ≥ 0
  const sigmaAt = (rR: number) => Math.max(0, sigmaMax * (1.0 / rR - 1.0 / rInf));

  // Compute radial profile for the 2D chart
  const radialProfile = useMemo(() => {
    const pts = [];
    for (let i = 1; i <= 100; i++) {
      const rR = 0.3 + (i / 100) * 2.7; // r/R_s from 0.3 to 3.0
      const sigma = sigmaAt(rR);
      const deltaS = Math.tanh(sigma);
      const gtt = 1.0 - deltaS;
      const sech2 = 1 / Math.cosh(sigma) ** 2;
      const Tc = Math.cosh(sigma) ** 2;
      const Ce = 2.0 + Math.log(1 + sigma) * (1 - deltaS * 0.3);
      pts.push({
        rR: parseFloat(rR.toFixed(3)),
        sigma: parseFloat(Math.min(sigma, 10).toFixed(3)),
        deltaS: parseFloat(deltaS.toFixed(5)),
        gtt: parseFloat(gtt.toFixed(6)),
        sech2: parseFloat(sech2.toFixed(6)),
        Tc: parseFloat(Math.min(Tc, 500).toFixed(1)),
        Ce: parseFloat(Ce.toFixed(3)),
      });
    }
    return pts;
  }, [sigmaMax]);

  // Compute layered shell colors from radial profile
  const shells = useMemo(() => {
    const layers = [];
    const nShells = 12;
    for (let i = 0; i < nShells; i++) {
      const rR = 0.3 + (i / (nShells - 1)) * 2.2; // 0.3 to 2.5
      const sigma = sigmaAt(rR);
      const deltaS = Math.tanh(sigma);
      // Color: blue core → yellow transition → orange/red exterior
      const t = deltaS;
      const r = 0.1 + t * 0.8;
      const g = 0.3 + (1 - Math.abs(t - 0.5) * 2) * 0.5;
      const b = 1.0 - t * 0.8;
      const color = new THREE.Color(r, g, b);
      const opacity = 0.06 + (1 - Math.abs(deltaS - 0.8)) * 0.08;
      layers.push({ radius: rR, color, opacity, deltaS });
    }
    return layers;
  }, [sigmaMax]);

  // Key values at specific radii — matches diagram zones
  const coreValues = useMemo(() => {
    const sCore = sigmaAt(0.35);
    const sHighCoh = sigmaAt(0.5);
    const sTransition = sigmaAt(0.85);
    const sRedist = sigmaAt(1.0);
    const sHorizon = sigmaAt(1.5);
    const dsCore = Math.tanh(sCore);
    const dsHighCoh = Math.tanh(sHighCoh);
    const dsTransition = Math.tanh(sTransition);
    const dsRedist = Math.tanh(sRedist);
    const dsHorizon = Math.tanh(sHorizon);
    return {
      core: { deltaS: dsCore, gtt: 1 - dsCore, Tc: Math.cosh(sCore) ** 2, Ce: 2 + Math.log(1 + sCore) * (1 - dsCore * 0.3) },
      highCoherence: { deltaS: dsHighCoh, gtt: 1 - dsHighCoh, Tc: Math.cosh(sHighCoh) ** 2, Ce: 2 + Math.log(1 + sHighCoh) * (1 - dsHighCoh * 0.3) },
      transition: { deltaS: dsTransition, gtt: 1 - dsTransition, Tc: Math.cosh(sTransition) ** 2 },
      redistribution: { deltaS: dsRedist, gtt: 1 - dsRedist, Tc: Math.cosh(sRedist) ** 2 },
      horizon: { deltaS: dsHorizon, gtt: 1 - dsHorizon, Tc: Math.cosh(sHorizon) ** 2 },
    };
  }, [sigmaMax]);

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3 flex-wrap">
            <CardTitle className="text-xl">3D Black Hole Core Visualizer</CardTitle>
            <DerivationBadge status="derived" />
            <Badge variant="secondary">Three.js</Badge>
            <ChartTypeBadge type="model" />
            <Badge variant="outline" className="text-green-400 border-green-600">gap49, gap96</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">
            BRT black hole: &sigma;(r) radial field, &Delta;S = tanh(&sigma;).
            The metric g_tt = 1 &minus; tanh(|&sigma;|) &gt; 0 <strong>always</strong> &mdash; no singularity forms.
            Even at Planck density, &Delta;S saturates below 1: the core fills up with information
            rather than collapsing. Curvature &prop; sech&sup2;(&sigma;) localizes at the transition surface,
            not at a point &mdash; the Bekenstein-Hawking area bound emerges geometrically.
          </p>
        </CardContent>
      </Card>

      <GuidedDemo onLoadExample={() => loadExample('blackhole')}>
        <ParamSlider label="Core Density" value={coreDensity} min={0.1} max={2.0} step={0.05}
          format={(v) => v.toFixed(2)} onChange={(v) => setParam('coreDensity', v)}
          description="Central density (controls σ_max)" />
        <ParamSlider label="ΔS Saturation" value={deltaSaturation} min={0.9} max={0.999} step={0.001}
          format={(v) => v.toFixed(3)} onChange={(v) => setParam('deltaSaturation', v)}
          description="Maximum bounded drift (always < 1)" />
      </GuidedDemo>

      <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
        {/* Side panel */}
        <Card className="bg-slate-900 border-slate-700 lg:col-span-1">
          <CardHeader><CardTitle className="text-base">Structure</CardTitle></CardHeader>
          <CardContent className="space-y-4">
            <div className="space-y-2">
              <button
                onClick={() => setShowSlice(!showSlice)}
                className={`text-xs px-3 py-1.5 rounded border transition-colors w-full ${showSlice ? 'bg-amber-900/30 border-amber-600 text-amber-300' : 'border-slate-600 text-slate-400'}`}
              >
                {showSlice ? 'Hide Cross-Section' : 'Show Cross-Section'}
              </button>
              {showSlice && (
                <div className="space-y-1">
                  <div className="flex justify-between text-xs">
                    <span className="text-slate-400">Slice Position</span>
                    <span className="font-mono text-slate-300">{slicePos.toFixed(1)}</span>
                  </div>
                  <Slider min={-3} max={3} step={0.1} value={[slicePos]} onValueChange={([v]) => setSlicePos(v)} />
                </div>
              )}
            </div>

            <div className="bg-slate-800 rounded-lg p-3 space-y-2">
              <p className="text-xs text-slate-400 font-medium">Zone Values (from BRT math):</p>
              <div className="space-y-1.5">
                <div className="border-l-2 border-blue-500 pl-2">
                  <p className="text-xs text-blue-300 font-medium">Finite Regular Core</p>
                  <p className="text-xs font-mono text-slate-300">&mu;s = {coreValues.core.deltaS.toFixed(4)}, T_c = {Math.min(coreValues.core.Tc, 500).toFixed(0)}</p>
                  <p className="text-xs font-mono text-slate-300">C_e = {coreValues.core.Ce.toFixed(2)} — No Singularity</p>
                </div>
                <div className="border-l-2 border-indigo-500 pl-2">
                  <p className="text-xs text-indigo-300 font-medium">High-Coherence Interior</p>
                  <p className="text-xs font-mono text-slate-300">&mu;s = {coreValues.highCoherence.deltaS.toFixed(4)}, T_c = {Math.min(coreValues.highCoherence.Tc, 500).toFixed(0)}</p>
                  <p className="text-xs font-mono text-slate-300">C_e = {coreValues.highCoherence.Ce.toFixed(2)}</p>
                </div>
                <div className="border-l-2 border-yellow-500 pl-2">
                  <p className="text-xs text-yellow-300 font-medium">Transition — Mode Locking</p>
                  <p className="text-xs font-mono text-slate-300">&mu;s = {coreValues.transition.deltaS.toFixed(4)}, T_c = {Math.min(coreValues.transition.Tc, 500).toFixed(0)}</p>
                </div>
                <div className="border-l-2 border-orange-500 pl-2">
                  <p className="text-xs text-orange-300 font-medium">Coherence Redistribution</p>
                  <p className="text-xs font-mono text-slate-300">&mu;s = {coreValues.redistribution.deltaS.toFixed(4)}, T_c = {Math.min(coreValues.redistribution.Tc, 500).toFixed(0)}</p>
                </div>
                <div className="border-l-2 border-red-500 pl-2">
                  <p className="text-xs text-red-300 font-medium">Event Horizon</p>
                  <p className="text-xs font-mono text-slate-300">&mu;s = {coreValues.horizon.deltaS.toFixed(4)}, g_tt = {coreValues.horizon.gtt.toFixed(4)} &gt; 0</p>
                </div>
              </div>
            </div>

            <div className="bg-emerald-950/30 rounded-lg p-3 border border-emerald-800/50">
              <p className="text-xs text-emerald-300">
                <strong>Key:</strong> g_tt &gt; 0 at every radius &mdash;
                no singularity, no information loss.
                At Planck density &Delta;S &rarr; 0.999... (saturates, never 1).
                The core fills up &mdash; it doesn&apos;t collapse.
              </p>
            </div>
          </CardContent>
        </Card>

        {/* 3D Canvas */}
        <Card className="bg-slate-900 border-slate-700 lg:col-span-3">
          <CardContent className="p-2">
            <div className="h-[500px] rounded-lg overflow-hidden bg-slate-950 relative">
              <div className="absolute top-3 left-3 z-10 pointer-events-none">
                <div className="bg-black/60 backdrop-blur-sm rounded px-3 py-2 text-xs space-y-0.5">
                  <p className="text-slate-300 font-medium mb-1">BRT Black Hole — No Singularity</p>
                  <p><span className="text-blue-400">Core &mu;s:</span> <span className="font-mono text-white">{coreValues.core.deltaS.toFixed(4)}</span></p>
                  <p><span className="text-amber-400">T_c(core):</span> <span className="font-mono text-white">{Math.min(coreValues.core.Tc, 500).toFixed(0)}</span></p>
                  <p><span className="text-indigo-400">C_e(core):</span> <span className="font-mono text-white">{coreValues.core.Ce.toFixed(2)}</span></p>
                  <p><span className="text-emerald-400">g_tt:</span> <span className="font-mono text-white">{coreValues.core.gtt.toFixed(5)} &gt; 0</span></p>
                  <p className="text-emerald-500 font-medium mt-1">g_tt &gt; 0 always &#10003;</p>
                </div>
              </div>
              <Canvas camera={{ position: [0, 2, 5], fov: 50 }}>
                <ambientLight intensity={0.25} />
                <pointLight position={[5, 5, 5]} intensity={0.8} color="#818cf8" />
                <pointLight position={[-5, -3, 3]} intensity={0.4} color="#34d399" />
                <directionalLight position={[0, 5, 0]} intensity={0.3} />
                {/* Layered shells — smooth radial gradient */}
                {shells.map((s, i) => (
                  <RadialShell key={i} radius={s.radius} color={s.color} opacity={s.opacity}
                    wireframe={i % 3 === 1} />
                ))}
                {/* Bright coherent core */}
                <CoherentCore radius={0.25} sigma={sigmaAt(0.35)} />
                <SlicePlane visible={showSlice} position={slicePos} />
                <ZoneLabels sigmaMax={sigmaMax} />
                <OrbitControls enablePan enableZoom enableRotate autoRotate autoRotateSpeed={0.5}
                  minDistance={2} maxDistance={15} />
                {/* Background */}
                <mesh>
                  <sphereGeometry args={[50, 32, 32]} />
                  <meshBasicMaterial color="#050510" side={THREE.BackSide} />
                </mesh>
              </Canvas>
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Radial Profile Chart */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Radial Field Profile: &sigma;(r), &Delta;S(r), g_tt(r)</CardTitle>
            <Badge variant="outline" className="text-emerald-400 border-emerald-600">g_tt &gt; 0 everywhere</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <ResponsiveContainer width="100%" height={320}>
            <LineChart data={radialProfile} margin={{ top: 5, right: 20, bottom: 45, left: 20 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
              <XAxis dataKey="rR" tick={{ fill: '#94a3b8', fontSize: 12 }}
                label={{ value: 'r / R_s', position: 'insideBottom', offset: -5, style: { fill: '#94a3b8', fontSize: 12 } }} />
              <YAxis tick={{ fill: '#94a3b8', fontSize: 12 }} domain={[0, 1]}
                label={{ value: 'Field value', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 12 } }} />
              <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569' }} />
              <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 12 }} />
              <Line type="monotone" dataKey="deltaS" name="ΔS = tanh(σ)" stroke="#3b82f6" strokeWidth={2.5} dot={false} />
              <Line type="monotone" dataKey="gtt" name="g_tt = 1 - ΔS" stroke="#22c55e" strokeWidth={2} dot={false} />
              <Line type="monotone" dataKey="sech2" name="sech²(σ) — curvature" stroke="#f59e0b" strokeWidth={2} strokeDasharray="5 5" dot={false} />
              <ReferenceLine y={0.800} stroke="#a855f7" strokeDasharray="3 3"
                label={{ value: 'σ* emergence', fill: '#a855f7', fontSize: 10 }} />
            </LineChart>
          </ResponsiveContainer>
          <p className="text-xs text-slate-400 italic mt-2">
            &Delta;S = tanh(&sigma;) saturates below 1 at every radius &mdash; curvature peaks at the transition
            zone (sech&sup2; localization) then decays. The core remains finite and regular.
          </p>
        </CardContent>
      </Card>

      {/* Physics explanation */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader><CardTitle className="text-base">BRT vs Classical Black Hole</CardTitle></CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="p-4 bg-red-950/20 rounded-lg border border-red-800/30">
              <h4 className="text-red-300 font-semibold mb-2">Classical GR</h4>
              <ul className="text-xs text-slate-400 space-y-1">
                <li>&bull; g_tt &rarr; 0 at horizon (coordinate singularity)</li>
                <li>&bull; g_tt &rarr; &minus;&infin; at center (curvature singularity)</li>
                <li>&bull; Information lost behind horizon</li>
                <li>&bull; Infinite density at r = 0</li>
              </ul>
            </div>
            <div className="p-4 bg-emerald-950/20 rounded-lg border border-emerald-800/30">
              <h4 className="text-emerald-300 font-semibold mb-2">BRT (Bounded)</h4>
              <ul className="text-xs text-slate-400 space-y-1">
                <li>&bull; g_tt = 1 &minus; tanh(|&sigma;|) &gt; 0 always &mdash; causal contact never severed</li>
                <li>&bull; &Delta;S &lt; 1 at every radius, including Planck density</li>
                <li>&bull; At Planck scale: &sigma; &rarr; &infin; but &Delta;S = tanh(&sigma;) &rarr; 0.999... &mdash; saturates, never reaches 1</li>
                <li>&bull; Information capacity fills up, core doesn&apos;t collapse</li>
                <li>&bull; Curvature &prop; sech&sup2;(&sigma;) localizes at transition surface &mdash; Bekenstein-Hawking area bound emerges</li>
                <li>&bull; Finite density, finite curvature, no singularity</li>
              </ul>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Hawking radiation as saturation leakage */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader><CardTitle className="text-base">Hawking Radiation in BRT: Saturation Leakage</CardTitle></CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="p-4 bg-red-950/20 rounded-lg border border-red-800/30">
              <h4 className="text-red-300 font-semibold mb-2">Classical Picture</h4>
              <ul className="text-xs text-slate-400 space-y-1">
                <li>&bull; Hawking radiation is a quantum correction on a singular background</li>
                <li>&bull; Virtual pair splits at the horizon; one falls into the singularity</li>
                <li>&bull; &ldquo;Evaporation&rdquo; from a geometry that is already pathological</li>
                <li>&bull; Information paradox: what happens to the infallen partner?</li>
              </ul>
            </div>
            <div className="p-4 bg-emerald-950/20 rounded-lg border border-emerald-800/30">
              <h4 className="text-emerald-300 font-semibold mb-2">BRT Picture</h4>
              <ul className="text-xs text-slate-400 space-y-1">
                <li>&bull; Interior fills up: &Delta;S &rarr; 1&minus; (saturation, never singular)</li>
                <li>&bull; Transition zone = information boundary where sech&sup2;(&sigma;) peaks</li>
                <li>&bull; Curvature concentrates at the boundary, not a point</li>
                <li>&bull; Once saturated, the only way to maintain |&Delta;S| &lt; 1 is to shed coherence outward</li>
                <li>&bull; Hawking leakage = the bounded system relaxing from a saturated state</li>
                <li>&bull; No information paradox: g_tt &gt; 0 means causal contact is never severed</li>
              </ul>
            </div>
          </div>
          <div className="mt-4 p-3 bg-amber-950/20 rounded-lg border border-amber-800/30">
            <p className="text-xs text-amber-200">
              <strong>The inversion:</strong> In GR, Hawking radiation is mysterious &mdash; quantum fields on a
              classical singularity. In BRT, it&apos;s inevitable &mdash; a finite-capacity reservoir that has
              filled up MUST leak to stay bounded. The radiation is not &ldquo;evaporation from a
              singularity&rdquo; but relaxation from saturation. The temperature T &prop; sech&sup2;(&sigma;)
              peaks at the transition surface, exactly where the curvature localizes.
            </p>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
