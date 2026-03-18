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

function EventHorizon({ radius, opacity }: { radius: number; opacity: number }) {
  const meshRef = useRef<THREE.Mesh>(null);
  useFrame((_, delta) => { if (meshRef.current) meshRef.current.rotation.y += delta * 0.1; });
  return (
    <mesh ref={meshRef}>
      <sphereGeometry args={[radius, 64, 64]} />
      <meshStandardMaterial color="#1a1a2e" transparent opacity={opacity} side={THREE.DoubleSide} />
    </mesh>
  );
}

function TransitionZone({ innerRadius, outerRadius, deltaS }: { innerRadius: number; outerRadius: number; deltaS: number }) {
  const meshRef = useRef<THREE.Mesh>(null);
  const color = useMemo(() => new THREE.Color(0.3 + deltaS * 0.5, 0.1 + (1 - deltaS) * 0.4, 0.6 + (1 - deltaS) * 0.3), [deltaS]);
  useFrame((_, delta) => { if (meshRef.current) { meshRef.current.rotation.y -= delta * 0.05; meshRef.current.rotation.x += delta * 0.02; } });
  const midRadius = (innerRadius + outerRadius) / 2;
  return (
    <mesh ref={meshRef}>
      <sphereGeometry args={[midRadius, 48, 48]} />
      <meshStandardMaterial color={color} transparent opacity={0.35} wireframe />
    </mesh>
  );
}

function CoherentCore({ radius, Ce }: { radius: number; Ce: number }) {
  const meshRef = useRef<THREE.Mesh>(null);
  const glowRef = useRef<THREE.Mesh>(null);
  const intensity = Math.min(Ce / 3, 1);
  useFrame((_, delta) => {
    if (meshRef.current) { meshRef.current.rotation.y += delta * 0.3; meshRef.current.rotation.z += delta * 0.1; }
    if (glowRef.current) { const scale = 1 + Math.sin(Date.now() * 0.002) * 0.05; glowRef.current.scale.setScalar(scale); }
  });
  return (
    <group>
      <mesh ref={glowRef}>
        <sphereGeometry args={[radius * 1.3, 32, 32]} />
        <meshStandardMaterial color="#60a5fa" transparent opacity={0.15 * intensity} side={THREE.BackSide} />
      </mesh>
      <mesh ref={meshRef}>
        <sphereGeometry args={[radius, 32, 32]} />
        <meshStandardMaterial
          color={new THREE.Color(0.3 + intensity * 0.3, 0.5 + intensity * 0.3, 1.0)}
          emissive={new THREE.Color(0.1, 0.2 * intensity, 0.5 * intensity)}
          emissiveIntensity={intensity * 2}
          metalness={0.5}
          roughness={0.3}
        />
      </mesh>
    </group>
  );
}

function SlicePlane({ visible, position }: { visible: boolean; position: number }) {
  if (!visible) return null;
  return (
    <mesh position={[0, 0, position]}>
      <planeGeometry args={[6, 6]} />
      <meshStandardMaterial color="#f59e0b" transparent opacity={0.1} side={THREE.DoubleSide} />
    </mesh>
  );
}

function InfoLabels() {
  return (
    <Billboard follow lockX={false} lockY={false} lockZ={false}>
      <Text position={[0, 3, 0]} fontSize={0.2} color="#94a3b8" anchorX="center">BRT Black Hole Core</Text>
    </Billboard>
  );
}

export default function BlackHoleVisualizerTab() {
  const { params, setParam, loadExample } = useParameters();
  const coreDensity = params.coreDensity;
  const deltaSaturation = params.deltaSaturation;
  const [showSlice, setShowSlice] = useState(false);
  const [slicePos, setSlicePos] = useState(0);

  const deltaS = deltaSaturation * (1 - Math.exp(-3 * coreDensity));
  const Tc = 1 + (coreDensity * 200) / (1 + coreDensity * 5) * (1 / (1 - deltaS + 0.005));
  const Ce = 2.0 + Math.log(1 + coreDensity * 5) * (1 - deltaS * 0.3);
  const coreRadius = 0.3 + (1 - deltaS) * 0.5;
  const transitionInner = coreRadius + 0.2;
  const transitionOuter = transitionInner + 0.5;
  const eventHorizonRadius = 2.0;

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">3D Black Hole Core Visualizer</CardTitle>
            <DerivationBadge status="derived" />
            <Badge variant="secondary">Three.js</Badge>
            <ChartTypeBadge type="model" />
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">
            Interactive 3D model of the BRT black hole core. Explore the event horizon, transition zone,
            and stable coherent core. In BRT, &Delta;S saturates below 1, preventing singularities and
            forming a coherent, information-preserving interior.
          </p>
        </CardContent>
      </Card>

      {/* Guided Demo */}
      <GuidedDemo onLoadExample={() => loadExample('blackhole')}>
        <ParamSlider label="Core Density" value={coreDensity} min={0.1} max={2.0} step={0.05} format={(v) => v.toFixed(2)} onChange={(v) => setParam('coreDensity', v)} description="BH core density parameter" />
        <ParamSlider label="ΔS Saturation" value={deltaSaturation} min={0.9} max={0.999} step={0.001} format={(v) => v.toFixed(3)} onChange={(v) => setParam('deltaSaturation', v)} description="Maximum drift bound" />
      </GuidedDemo>

      <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
        <Card className="bg-slate-900 border-slate-700 lg:col-span-1">
          <CardHeader>
            <CardTitle className="text-base">View Controls</CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="space-y-2">
              <div className="flex items-center gap-2">
                <button
                  onClick={() => setShowSlice(!showSlice)}
                  className={`text-xs px-3 py-1.5 rounded border transition-colors ${showSlice ? 'bg-amber-900/30 border-amber-600 text-amber-300' : 'border-slate-600 text-slate-400'}`}
                >
                  {showSlice ? 'Hide Slice' : 'Show Slice'}
                </button>
              </div>
              {showSlice && (
                <div className="space-y-1">
                  <div className="flex justify-between text-xs">
                    <span className="text-slate-400">Slice Position</span>
                    <span className="font-mono text-slate-300">{slicePos.toFixed(1)}</span>
                  </div>
                  <Slider min={-2} max={2} step={0.1} value={[slicePos]} onValueChange={([v]) => setSlicePos(v)} />
                </div>
              )}
            </div>

            <div className="bg-slate-800 rounded-lg p-3 space-y-1">
              <p className="text-xs text-slate-400 font-medium mb-2">Live Values:</p>
              <p className="text-xs"><span className="text-emerald-400">&Delta;S:</span> <span className="font-mono text-slate-200">{deltaS.toFixed(4)}</span></p>
              <p className="text-xs"><span className="text-rose-400">T&#x1D9C;:</span> <span className="font-mono text-slate-200">{Math.min(Tc, 500).toFixed(1)}</span></p>
              <p className="text-xs"><span className="text-amber-400">C_e:</span> <span className="font-mono text-slate-200">{Ce.toFixed(3)}</span></p>
              <p className="text-xs"><span className="text-indigo-400">Core R:</span> <span className="font-mono text-slate-200">{coreRadius.toFixed(2)}</span></p>
            </div>

            <div className="bg-slate-800/50 rounded-lg p-3 border border-slate-700">
              <p className="text-xs text-slate-400">
                <strong>Legend:</strong><br />
                Dark outer sphere = Event Horizon<br />
                Wireframe = Transition Zone<br />
                Bright inner sphere = Coherent Core<br />
                Drag to rotate. Scroll to zoom.
              </p>
            </div>
          </CardContent>
        </Card>

        <Card className="bg-slate-900 border-slate-700 lg:col-span-3">
          <CardContent className="p-2">
            <div className="h-[500px] rounded-lg overflow-hidden bg-slate-950 relative">
              {/* HTML overlay HUD — always visible regardless of camera rotation */}
              <div className="absolute top-3 left-3 z-10 pointer-events-none">
                <div className="bg-black/60 backdrop-blur-sm rounded px-3 py-2 text-xs space-y-0.5">
                  <p className="text-slate-300 font-medium mb-1">BRT Black Hole Core</p>
                  <p><span className="text-emerald-400">&Delta;S:</span> <span className="font-mono text-white">{deltaS.toFixed(4)}</span></p>
                  <p><span className="text-rose-400">T&#x1D9C;:</span> <span className="font-mono text-white">{Math.min(Tc, 500).toFixed(1)}</span></p>
                  <p><span className="text-amber-400">C_e:</span> <span className="font-mono text-white">{Ce.toFixed(3)}</span></p>
                  <p><span className="text-indigo-400">Core R:</span> <span className="font-mono text-white">{coreRadius.toFixed(2)}</span></p>
                </div>
              </div>
              <Canvas camera={{ position: [0, 2, 5], fov: 50 }}>
                <ambientLight intensity={0.3} />
                <pointLight position={[5, 5, 5]} intensity={1} color="#818cf8" />
                <pointLight position={[-5, -3, 3]} intensity={0.5} color="#34d399" />
                <directionalLight position={[0, 5, 0]} intensity={0.4} />
                <EventHorizon radius={eventHorizonRadius} opacity={0.15} />
                <TransitionZone innerRadius={transitionInner} outerRadius={transitionOuter} deltaS={deltaS} />
                <CoherentCore radius={coreRadius} Ce={Ce} />
                <SlicePlane visible={showSlice} position={slicePos} />
                <InfoLabels />
                <OrbitControls enablePan enableZoom enableRotate autoRotate={false} minDistance={2} maxDistance={15} />
                <mesh>
                  <sphereGeometry args={[50, 32, 32]} />
                  <meshBasicMaterial color="#0a0a1a" side={THREE.BackSide} />
                </mesh>
              </Canvas>
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}
