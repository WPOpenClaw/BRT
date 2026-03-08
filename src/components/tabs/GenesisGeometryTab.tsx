import { useState, useRef, useMemo, useCallback } from 'react';
import { Canvas, useFrame, ThreeEvent } from '@react-three/fiber';
import { OrbitControls, Text, Line, Billboard } from '@react-three/drei';
import * as THREE from 'three';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Slider } from '../ui/slider';
import { DerivationBadge } from '../ui/derivation-badge';
import { ChartTypeBadge } from '../ui/chart-type-badge';
import CinematicController, { startCanvasRecording, downloadBlob } from '../../../video/CinematicController';

// ─── Physics ───────────────────────────────────────────────────────
// tanh²(σ) + sech²(σ) = 1 is the master identity.
// ΔS = tanh(σ), response = sech²(σ)

const ALPHA_K = 7 / 8; // 0.875 — EPRL coherent-state width
const FE56_BEA = 8.7903; // MeV — Fe-56 binding energy per nucleon
const C12_BEA = 7.6801;  // MeV — C-12 binding energy per nucleon
const BEA_RATIO = C12_BEA / FE56_BEA; // 0.8737 ≈ 7/8

// Three scale anchors (log10 of length in meters)
const SCALE_UV = -35;    // Planck
const SCALE_MID = -12;   // Nuclear/atomic (geometric mean of -15 and -8)
const SCALE_IR = 26;     // Hubble

// ─── σ field: maps a log-scale position to σ value ────────────────
function sigmaField(logScale: number, sigmaMax: number): number {
  // UV: σ large (saturated). IR at rest: σ small (linear). Mid: intermediate.
  // Smooth interpolation: σ = σ_max * exp(-((logScale - SCALE_UV) / width)²)
  // This puts the peak at the Planck scale and decays toward IR.
  const width = 25; // controls how fast saturation falls off
  const x = (logScale - SCALE_UV) / width;
  return sigmaMax * Math.exp(-x * x);
}

// ─── UV Seed (Planck-scale saturated geometry) ────────────────────
function UVSeed({ sigmaMax }: { sigmaMax: number }) {
  const meshRef = useRef<THREE.Mesh>(null);
  const sigma = sigmaField(SCALE_UV, sigmaMax);
  const deltaS = Math.tanh(sigma);
  const sech2 = 1 / Math.cosh(sigma) ** 2;

  // Color: hot violet at saturation
  const color = useMemo(() =>
    new THREE.Color().setHSL(0.78 - deltaS * 0.1, 0.9, 0.3 + deltaS * 0.4),
    [deltaS]
  );

  useFrame((_, dt) => {
    if (meshRef.current) {
      meshRef.current.rotation.y += dt * 0.2;
      meshRef.current.rotation.x += dt * 0.05;
    }
  });

  return (
    <group position={[-4, 0, 0]}>
      {/* Glow shell */}
      <mesh>
        <sphereGeometry args={[1.3, 32, 32]} />
        <meshStandardMaterial color="#a78bfa" transparent opacity={0.08 + deltaS * 0.12} side={THREE.BackSide} />
      </mesh>
      {/* Core — saturated geometry */}
      <mesh ref={meshRef}>
        <icosahedronGeometry args={[1.0, 2]} />
        <meshStandardMaterial
          color={color}
          emissive={color}
          emissiveIntensity={deltaS * 1.5}
          wireframe
          transparent
          opacity={0.6 + deltaS * 0.4}
        />
      </mesh>
      {/* Inner solid */}
      <mesh>
        <icosahedronGeometry args={[0.4, 1]} />
        <meshStandardMaterial
          color="#c084fc"
          emissive="#7c3aed"
          emissiveIntensity={deltaS * 2}
          metalness={0.8}
          roughness={0.2}
        />
      </mesh>
      <Billboard>
        <Text position={[0, 1.8, 0]} fontSize={0.18} color="#c4b5fd" anchorX="center">
          UV Seed (Planck)
        </Text>
        <Text position={[0, -1.6, 0]} fontSize={0.13} color="#a78bfa" anchorX="center">
          {`\u03C3 = ${sigma.toFixed(2)}  \u0394S = ${deltaS.toFixed(4)}`}
        </Text>
        <Text position={[0, -1.9, 0]} fontSize={0.13} color="#a78bfa" anchorX="center">
          {`sech\u00B2 = ${sech2.toFixed(4)}  \u03B1\u2096 = ${ALPHA_K}`}
        </Text>
      </Billboard>
    </group>
  );
}

// ─── Fe/C Fixed Points (mid-scale nuclear anchors) ───────────────
function FeCAnchors({ sigmaMax }: { sigmaMax: number }) {
  const feRef = useRef<THREE.Mesh>(null);
  const cRef = useRef<THREE.Mesh>(null);
  const sigma = sigmaField(SCALE_MID, sigmaMax);
  const deltaS = Math.tanh(sigma);

  useFrame((_, dt) => {
    if (feRef.current) feRef.current.rotation.y -= dt * 0.15;
    if (cRef.current) cRef.current.rotation.y += dt * 0.25;
  });

  // Fe: orange-red ceiling
  // C: cyan-green gateway
  return (
    <group position={[0, 0, 0]}>
      {/* Iron — ceiling (top) */}
      <group position={[0, 1.2, 0]}>
        <mesh ref={feRef}>
          <dodecahedronGeometry args={[0.7, 0]} />
          <meshStandardMaterial
            color="#f97316"
            emissive="#ea580c"
            emissiveIntensity={0.8}
            metalness={0.9}
            roughness={0.1}
          />
        </mesh>
        <Billboard>
          <Text position={[0, 1.1, 0]} fontSize={0.15} color="#fb923c" anchorX="center">
            Fe-56 Ceiling
          </Text>
          <Text position={[0, 0.85, 0]} fontSize={0.11} color="#fdba74" anchorX="center">
            {`BE/A = ${FE56_BEA} MeV  \u0394S \u2192 1 (stay)`}
          </Text>
        </Billboard>
      </group>

      {/* Carbon — gateway (bottom) */}
      <group position={[0, -1.2, 0]}>
        <mesh ref={cRef}>
          <octahedronGeometry args={[0.6, 0]} />
          <meshStandardMaterial
            color="#06b6d4"
            emissive="#0891b2"
            emissiveIntensity={1.0}
            metalness={0.6}
            roughness={0.3}
            transparent
            opacity={0.85}
          />
        </mesh>
        <Billboard>
          <Text position={[0, -1.0, 0]} fontSize={0.15} color="#22d3ee" anchorX="center">
            C-12 Gateway
          </Text>
          <Text position={[0, -1.25, 0]} fontSize={0.11} color="#67e8f9" anchorX="center">
            {`BE/A = ${C12_BEA} MeV  \u0394S \u2248 1 (pass through)`}
          </Text>
        </Billboard>
      </group>

      {/* Bridge line Fe <-> C showing α_k ratio */}
      <Line
        points={[[0, 0.5, 0], [0, -0.6, 0]]}
        color="#fbbf24"
        lineWidth={2}
        dashed
        dashSize={0.1}
        gapSize={0.05}
      />
      <Billboard>
        <Text position={[0.8, 0, 0]} fontSize={0.13} color="#fbbf24" anchorX="left">
          {`\u03B1\u2096 = ${BEA_RATIO.toFixed(4)} \u2248 7/8`}
        </Text>
      </Billboard>

      <Billboard>
        <Text position={[0, 2.6, 0]} fontSize={0.16} color="#94a3b8" anchorX="center">
          Mid-Scale Anchors
        </Text>
        <Text position={[0, -2.6, 0]} fontSize={0.11} color="#64748b" anchorX="center">
          {`\u03C3 = ${sigma.toFixed(2)}  \u0394S = ${deltaS.toFixed(4)}`}
        </Text>
      </Billboard>
    </group>
  );
}

// ─── IR Cosmos (bounded Friedmann shell) ──────────────────────────
function IRCosmos({ sigmaMax }: { sigmaMax: number }) {
  const meshRef = useRef<THREE.Mesh>(null);
  const sigma = sigmaField(SCALE_IR, sigmaMax);
  const deltaS = Math.tanh(sigma);
  const sech2 = 1 / Math.cosh(sigma) ** 2;

  useFrame((_, dt) => {
    if (meshRef.current) {
      meshRef.current.rotation.y += dt * 0.03;
    }
  });

  // sech² ≈ 1 here → GR recovered, linear regime
  const opacity = 0.08 + sech2 * 0.15;

  return (
    <group position={[4, 0, 0]}>
      {/* Expanding shell */}
      <mesh ref={meshRef}>
        <sphereGeometry args={[1.2, 48, 48]} />
        <meshStandardMaterial
          color="#3b82f6"
          transparent
          opacity={opacity}
          wireframe
          side={THREE.DoubleSide}
        />
      </mesh>
      {/* Inner glow — the "gravity is weak" linear tail */}
      <mesh>
        <sphereGeometry args={[0.3, 16, 16]} />
        <meshStandardMaterial
          color="#60a5fa"
          emissive="#2563eb"
          emissiveIntensity={0.5}
          metalness={0.3}
          roughness={0.7}
        />
      </mesh>
      <Billboard>
        <Text position={[0, 1.8, 0]} fontSize={0.18} color="#93c5fd" anchorX="center">
          IR Cosmos (Hubble)
        </Text>
        <Text position={[0, -1.6, 0]} fontSize={0.13} color="#60a5fa" anchorX="center">
          {`\u03C3 = ${sigma.toFixed(4)}  \u0394S \u2248 \u03C3 (linear)`}
        </Text>
        <Text position={[0, -1.9, 0]} fontSize={0.13} color="#60a5fa" anchorX="center">
          {`sech\u00B2 \u2248 ${sech2.toFixed(6)} \u2192 GR recovered`}
        </Text>
      </Billboard>
    </group>
  );
}

// ─── Connecting geodesics (UV → Mid → IR) ────────────────────────
function ScaleBridge() {
  return (
    <group>
      {/* UV → Mid */}
      <Line
        points={[[-2.8, 0, 0], [-1.2, 0, 0]]}
        color="#8b5cf6"
        lineWidth={1.5}
        dashed
        dashSize={0.15}
        gapSize={0.08}
      />
      <Billboard>
        <Text position={[-2, 0.4, 0]} fontSize={0.1} color="#a78bfa" anchorX="center">
          10^-35 m ... 10^-12 m
        </Text>
      </Billboard>

      {/* Mid → IR */}
      <Line
        points={[[1.2, 0, 0], [2.8, 0, 0]]}
        color="#3b82f6"
        lineWidth={1.5}
        dashed
        dashSize={0.15}
        gapSize={0.08}
      />
      <Billboard>
        <Text position={[2, 0.4, 0]} fontSize={0.1} color="#60a5fa" anchorX="center">
          10^-12 m ... 10^26 m
        </Text>
      </Billboard>

      {/* Dynamic range label */}
      <Billboard>
        <Text position={[0, -3.5, 0]} fontSize={0.16} color="#cbd5e1" anchorX="center">
          Dynamic range: ~10^61 in length scale
        </Text>
        <Text position={[0, -3.9, 0]} fontSize={0.12} color="#94a3b8" anchorX="center">
          tanh^2(sigma) + sech^2(sigma) = 1   everywhere
        </Text>
      </Billboard>
    </group>
  );
}

// ─── σ surface: a 2D tanh response curve floating in the scene ───
function TanhSurface({ sigmaMax }: { sigmaMax: number }) {
  const points = useMemo(() => {
    const pts: [number, number, number][] = [];
    for (let i = 0; i <= 80; i++) {
      const s = (i / 80) * sigmaMax;
      const x = -4 + (i / 80) * 8; // map across the scene width
      const y = Math.tanh(s) * 2 - 3; // tanh curve, shifted down
      pts.push([x, y, -2]);
    }
    return pts;
  }, [sigmaMax]);

  const sech2Points = useMemo(() => {
    const pts: [number, number, number][] = [];
    for (let i = 0; i <= 80; i++) {
      const s = (i / 80) * sigmaMax;
      const x = -4 + (i / 80) * 8;
      const y = (1 / Math.cosh(s) ** 2) * 2 - 3;
      pts.push([x, y, -2]);
    }
    return pts;
  }, [sigmaMax]);

  return (
    <group>
      <Line points={points} color="#34d399" lineWidth={2} />
      <Line points={sech2Points} color="#f472b6" lineWidth={2} />
      <Billboard>
        <Text position={[-4.5, -1.5, -2]} fontSize={0.12} color="#34d399" anchorX="right">
          tanh(sigma)
        </Text>
        <Text position={[-4.5, -1.0, -2]} fontSize={0.12} color="#f472b6" anchorX="right">
          sech^2(sigma)
        </Text>
      </Billboard>
      {/* Saturation line at ΔS = 1 */}
      <Line
        points={[[-4, -1, -2], [4, -1, -2]]}
        color="#475569"
        lineWidth={1}
        dashed
        dashSize={0.2}
        gapSize={0.1}
      />
      <Billboard>
        <Text position={[4.3, -1, -2]} fontSize={0.1} color="#475569" anchorX="left">
          |DS| = 1
        </Text>
      </Billboard>
    </group>
  );
}

// ─── Main Tab ─────────────────────────────────────────────────────
export default function GenesisGeometryTab() {
  const [sigmaMax, setSigmaMax] = useState(3.0);
  const [scaleSlider, setScaleSlider] = useState(0); // -35 to +26

  // Cinematic playback state
  const [cinePlaying, setCinePlaying] = useState(false);
  const [cineTime, setCineTime] = useState(0);
  const [cineAct, setCineAct] = useState('');
  const [cineOverlay, setCineOverlay] = useState<{ title: string; subtitle: string } | null>(null);
  const [isRecording, setIsRecording] = useState(false);
  const recorderRef = useRef<{ stop: () => Promise<Blob> } | null>(null);
  const canvasRef = useRef<HTMLCanvasElement | null>(null);

  const handleTimeUpdate = useCallback((time: number, act: string, overlay: { title: string; subtitle: string } | null) => {
    setCineTime(time);
    setCineAct(act);
    setCineOverlay(overlay);
  }, []);

  const handleCineComplete = useCallback(() => {
    setCinePlaying(false);
    if (recorderRef.current) {
      recorderRef.current.stop().then((blob) => {
        downloadBlob(blob, `brt_genesis_${Date.now()}.webm`);
        setIsRecording(false);
        recorderRef.current = null;
      });
    }
  }, []);

  const startPlayback = useCallback((record: boolean) => {
    setCinePlaying(true);
    setCineTime(0);
    if (record) {
      // Find the canvas element after a tick
      requestAnimationFrame(() => {
        const canvas = document.querySelector('.genesis-canvas canvas') as HTMLCanvasElement;
        if (canvas) {
          canvasRef.current = canvas;
          recorderRef.current = startCanvasRecording(canvas, 60);
          setIsRecording(true);
        }
      });
    }
  }, []);

  const stopPlayback = useCallback(() => {
    setCinePlaying(false);
    if (recorderRef.current) {
      recorderRef.current.stop().then((blob) => {
        downloadBlob(blob, `brt_genesis_${Date.now()}.webm`);
        setIsRecording(false);
        recorderRef.current = null;
      });
    }
  }, []);

  const logScale = SCALE_UV + ((scaleSlider + 35) / 61) * (SCALE_IR - SCALE_UV);
  const sigma = sigmaField(logScale, sigmaMax);
  const deltaS = Math.tanh(sigma);
  const sech2 = 1 / Math.cosh(sigma) ** 2;

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Genesis Geometry: Bounded Response Across 10^61</CardTitle>
            <DerivationBadge status="derived" />
            <Badge variant="secondary">Three.js</Badge>
            <ChartTypeBadge type="model" />
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">
            Three-layer 3D model of the bounded-response manifold. The same identity
            tanh<sup>2</sup>(&sigma;) + sech<sup>2</sup>(&sigma;) = 1 governs physics from the
            Planck scale (10<sup>-35</sup> m) through nuclear structure (Fe-56 ceiling, C-12 gateway)
            to the Hubble radius (10<sup>26</sup> m). Gravity is not a force carrier &mdash;
            it is the infrared limit of this geometry, the linear tail at &sigma; &laquo; 1.
          </p>
        </CardContent>
      </Card>

      <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
        {/* Controls */}
        <Card className="bg-slate-900 border-slate-700 lg:col-span-1">
          <CardHeader>
            <CardTitle className="text-base">Controls</CardTitle>
          </CardHeader>
          <CardContent className="space-y-5">
            <div className="space-y-2">
              <div className="flex justify-between text-xs">
                <span className="text-slate-400">&sigma;<sub>max</sub> (UV saturation)</span>
                <span className="font-mono text-slate-300">{sigmaMax.toFixed(1)}</span>
              </div>
              <Slider min={0.5} max={6} step={0.1} value={[sigmaMax]} onValueChange={([v]) => setSigmaMax(v)} />
              <p className="text-xs text-slate-500">Controls how deeply saturated the UV seed is. Higher = more bounded.</p>
            </div>

            <div className="space-y-2">
              <div className="flex justify-between text-xs">
                <span className="text-slate-400">Scale probe (log<sub>10</sub> m)</span>
                <span className="font-mono text-slate-300">{logScale.toFixed(1)}</span>
              </div>
              <Slider min={-35} max={26} step={0.5} value={[scaleSlider]} onValueChange={([v]) => setScaleSlider(v)} />
              <p className="text-xs text-slate-500">Slide from Planck (10<sup>-35</sup>) to Hubble (10<sup>26</sup>).</p>
            </div>

            <div className="bg-slate-800 rounded-lg p-3 space-y-1">
              <p className="text-xs text-slate-400 font-medium mb-2">At probe scale:</p>
              <p className="text-xs"><span className="text-emerald-400">&sigma;:</span> <span className="font-mono text-slate-200">{sigma.toFixed(4)}</span></p>
              <p className="text-xs"><span className="text-emerald-400">&Delta;S = tanh(&sigma;):</span> <span className="font-mono text-slate-200">{deltaS.toFixed(6)}</span></p>
              <p className="text-xs"><span className="text-pink-400">sech&sup2;(&sigma;):</span> <span className="font-mono text-slate-200">{sech2.toFixed(6)}</span></p>
              <p className="text-xs"><span className="text-amber-400">tanh&sup2; + sech&sup2;:</span> <span className="font-mono text-slate-200">{(deltaS ** 2 + sech2).toFixed(10)}</span></p>
            </div>

            <div className="bg-slate-800/50 rounded-lg p-3 border border-slate-700 space-y-2">
              <p className="text-xs font-medium text-slate-400">Key invariants:</p>
              <p className="text-xs text-slate-300">&alpha;<sub>k</sub> = 7/8 = {ALPHA_K}</p>
              <p className="text-xs text-slate-300">BE/A ratio = {BEA_RATIO.toFixed(4)}</p>
              <p className="text-xs text-slate-300">Match: {((1 - Math.abs(BEA_RATIO - ALPHA_K) / ALPHA_K) * 100).toFixed(2)}%</p>
              <p className="text-xs text-slate-300">Dynamic range: 10<sup>61</sup></p>
            </div>

            <div className="bg-slate-800/50 rounded-lg p-3 border border-slate-700 space-y-2">
              <p className="text-xs font-medium text-slate-400">Cinematic Playback</p>
              <div className="flex gap-2">
                {!cinePlaying ? (
                  <>
                    <button
                      onClick={() => startPlayback(false)}
                      className="flex-1 px-2 py-1.5 text-xs bg-purple-600 hover:bg-purple-500 text-white rounded transition-colors"
                    >
                      Play
                    </button>
                    <button
                      onClick={() => startPlayback(true)}
                      className="flex-1 px-2 py-1.5 text-xs bg-red-700 hover:bg-red-600 text-white rounded transition-colors"
                    >
                      Record
                    </button>
                  </>
                ) : (
                  <button
                    onClick={stopPlayback}
                    className="flex-1 px-2 py-1.5 text-xs bg-slate-600 hover:bg-slate-500 text-white rounded transition-colors"
                  >
                    {isRecording ? 'Stop & Save' : 'Stop'}
                  </button>
                )}
              </div>
              <p className="text-xs text-slate-500">
                Play: 2-min cinematic flythrough (Planck to Earth).
                Record: captures WebM video to download.
              </p>
            </div>

            <div className="bg-slate-800/50 rounded-lg p-3 border border-slate-700">
              <p className="text-xs text-slate-400">
                <strong>Legend:</strong><br />
                <span className="text-purple-400">Purple icosahedron</span> = UV seed (EPRL vertex)<br />
                <span className="text-orange-400">Orange dodecahedron</span> = Fe-56 ceiling<br />
                <span className="text-cyan-400">Cyan octahedron</span> = C-12 gateway<br />
                <span className="text-blue-400">Blue sphere</span> = IR cosmos (Friedmann)<br />
                <span className="text-emerald-400">Green curve</span> = tanh(&sigma;)<br />
                <span className="text-pink-400">Pink curve</span> = sech&sup2;(&sigma;)<br />
                Drag to rotate. Scroll to zoom.
              </p>
            </div>
          </CardContent>
        </Card>

        {/* 3D Scene */}
        <Card className="bg-slate-900 border-slate-700 lg:col-span-3">
          <CardContent className="p-2">
            <div className="h-[600px] rounded-lg overflow-hidden bg-slate-950 genesis-canvas relative">
              {/* Cinematic HUD — top strip for BRT info + overlay text */}
              {cinePlaying && (
                <div className="absolute top-0 left-0 right-0 z-10 pointer-events-none">
                  <div className="flex items-start justify-between px-4 pt-3">
                    {/* Left: act + time */}
                    <div className="bg-black/60 backdrop-blur-sm rounded px-3 py-1.5 text-xs text-slate-300 space-y-0.5">
                      <p>Act: <span className="text-white font-medium">{cineAct}</span></p>
                      <p>Time: <span className="font-mono text-white">{cineTime.toFixed(1)}s</span> / 120s</p>
                      {isRecording && <p className="text-red-400 font-medium">REC</p>}
                    </div>
                    {/* Center: cinematic overlay title */}
                    {cineOverlay && (cineOverlay.title || cineOverlay.subtitle) && (
                      <div className="flex-1 text-center px-4">
                        {cineOverlay.title && (
                          <p className="text-white text-xl font-light tracking-wide drop-shadow-lg">
                            {cineOverlay.title}
                          </p>
                        )}
                        {cineOverlay.subtitle && (
                          <p className="text-slate-300 text-sm mt-1 drop-shadow-md">
                            {cineOverlay.subtitle}
                          </p>
                        )}
                      </div>
                    )}
                    {/* Right spacer for balance */}
                    <div className="w-24" />
                  </div>
                </div>
              )}
              <Canvas camera={{ position: [0, 1, 9], fov: 50 }}>
                <ambientLight intensity={0.25} />
                <pointLight position={[5, 5, 5]} intensity={0.8} color="#818cf8" />
                <pointLight position={[-5, -3, 3]} intensity={0.5} color="#34d399" />
                <pointLight position={[0, 3, -2]} intensity={0.4} color="#f97316" />
                <directionalLight position={[0, 5, 0]} intensity={0.3} />

                <UVSeed sigmaMax={sigmaMax} />
                <FeCAnchors sigmaMax={sigmaMax} />
                <IRCosmos sigmaMax={sigmaMax} />
                <ScaleBridge />
                <TanhSurface sigmaMax={sigmaMax} />

                <CinematicController
                  playing={cinePlaying}
                  speed={1}
                  onTimeUpdate={handleTimeUpdate}
                  onComplete={handleCineComplete}
                />

                {!cinePlaying && (
                  <OrbitControls
                    enablePan
                    enableZoom
                    enableRotate
                    autoRotate={false}
                    minDistance={3}
                    maxDistance={20}
                  />
                )}

                {/* Background */}
                <mesh>
                  <sphereGeometry args={[60, 32, 32]} />
                  <meshBasicMaterial color="#050510" side={THREE.BackSide} />
                </mesh>
              </Canvas>
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Interpretation cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        <Card className="bg-slate-900 border-purple-800/30">
          <CardHeader className="pb-2">
            <CardTitle className="text-sm text-purple-400">UV: The Seed</CardTitle>
          </CardHeader>
          <CardContent>
            <p className="text-xs text-slate-300 leading-relaxed">
              At 10<sup>-35</sup> m, &sigma; is large and &Delta;S &rarr; 1. The EPRL coherent-state width
              &alpha;<sub>k</sub> = 7/8 defines the shape of the seed geometry. This is not a field or a particle &mdash;
              it is a bounded 3-geometry whose IR shadow will later appear as gravity.
            </p>
          </CardContent>
        </Card>

        <Card className="bg-slate-900 border-amber-800/30">
          <CardHeader className="pb-2">
            <CardTitle className="text-sm text-amber-400">Mid: The Anchors</CardTitle>
          </CardHeader>
          <CardContent>
            <p className="text-xs text-slate-300 leading-relaxed">
              Fe-56 is the ceiling: &sigma; &rarr; &infin;, &Delta;S &rarr; 1, fusion halts.
              C-12 is the gateway: &Delta;S &asymp; 1, the Hoyle state passes through.
              BE/A(C)/BE/A(Fe) = 0.8737 &asymp; 7/8 &mdash; the same &alpha;<sub>k</sub>
              that appears at the Planck scale, now visible in nuclear structure.
            </p>
          </CardContent>
        </Card>

        <Card className="bg-slate-900 border-blue-800/30">
          <CardHeader className="pb-2">
            <CardTitle className="text-sm text-blue-400">IR: The Shadow</CardTitle>
          </CardHeader>
          <CardContent>
            <p className="text-xs text-slate-300 leading-relaxed">
              At 10<sup>26</sup> m, &sigma; &laquo; 1 and &Delta;S &asymp; &sigma;. The geometry is
              in its linear tail. Gravity looks weak because we live 60 orders of magnitude from the
              saturation boundary. sech<sup>2</sup>(&sigma;) &asymp; 1 &rarr; GR recovered.
              The hierarchy problem dissolves.
            </p>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}
