import React, { useRef, useState } from 'react';
import { Canvas, useFrame } from '@react-three/fiber';
import { OrbitControls, Sphere, Html } from '@react-three/drei';
import * as THREE from 'three';

interface LayerProps {
  radius: number;
  color: string;
  opacity: number;
  name: string;
  clipPlane: THREE.Plane;
  visible: boolean;
}

const Layer: React.FC<LayerProps> = ({ radius, color, opacity, name, clipPlane, visible }) => {
  const meshRef = useRef<THREE.Mesh>(null);

  useFrame(() => {
    if (meshRef.current) {
      meshRef.current.rotation.y += 0.005;
      meshRef.current.rotation.x += 0.002;
    }
  });

  if (!visible) return null;

  return (
    <Sphere ref={meshRef} args={[radius, 64, 64]}>
      <meshStandardMaterial 
        color={color} 
        transparent 
        opacity={opacity} 
        side={THREE.DoubleSide}
        clippingPlanes={[clipPlane]}
        clipIntersection={true}
        roughness={0.4}
        metalness={0.6}
      />
    </Sphere>
  );
};

export default function BlackHoleVisualizer() {
  const [sliceZ, setSliceZ] = useState(0);
  const [activeLayer, setActiveLayer] = useState<string | null>(null);

  // Create a clipping plane
  const clipPlane = new THREE.Plane(new THREE.Vector3(0, 0, 1), sliceZ);

  const layers = [
    { name: 'Event Horizon', radius: 4, color: '#ef4444', opacity: 0.3, desc: 'Coherence redistribution surface. ΔS ≈ 0.95, T^c ≈ 20' },
    { name: 'Transition Zone', radius: 3.2, color: '#f59e0b', opacity: 0.5, desc: 'Mode locking begins. ΔS ≈ 0.97, T^c ≈ 35' },
    { name: 'Stable Core', radius: 2.4, color: '#10b981', opacity: 0.7, desc: 'High-coherence interior. ΔS ≈ 0.985, T^c ≈ 67, C_e > 2.4' },
    { name: 'Central Core', radius: 1.2, color: '#3b82f6', opacity: 0.9, desc: 'Finite regular region, no singularity. ΔS ≈ 0.995, T^c up to 200, C_e ≈ 2.85' },
  ];

  return (
    <div className="flex flex-col md:flex-row gap-6 h-[500px] bg-zinc-900 rounded-xl overflow-hidden border border-zinc-800">
      <div className="flex-1 relative">
        <Canvas camera={{ position: [6, 4, 6], fov: 45 }} gl={{ localClippingEnabled: true }}>
          <ambientLight intensity={0.5} />
          <pointLight position={[10, 10, 10]} intensity={1.5} />
          <OrbitControls enableZoom={true} autoRotate autoRotateSpeed={0.5} />
          
          {layers.map((layer, i) => (
            <Layer 
              key={i} 
              radius={layer.radius} 
              color={layer.color} 
              opacity={layer.opacity} 
              name={layer.name}
              clipPlane={clipPlane}
              visible={true}
            />
          ))}
        </Canvas>
        
        <div className="absolute bottom-4 left-4 right-4 bg-black/50 backdrop-blur-md p-4 rounded-lg border border-white/10">
          <label className="text-xs font-medium text-zinc-300 mb-2 block flex justify-between">
            <span>Slice View (Z-Axis)</span>
            <span className="font-mono">{sliceZ.toFixed(1)}</span>
          </label>
          <input 
            type="range" 
            min="-4" 
            max="4" 
            step="0.1" 
            value={sliceZ} 
            onChange={(e) => setSliceZ(parseFloat(e.target.value))}
            className="w-full h-1.5 bg-zinc-700 rounded-lg appearance-none cursor-pointer accent-indigo-500"
          />
        </div>
      </div>
      
      <div className="w-full md:w-64 bg-zinc-950 p-4 border-l border-zinc-800 flex flex-col gap-4 overflow-y-auto">
        <h4 className="text-sm font-semibold text-zinc-100 mb-2">BRT Core Structure</h4>
        {layers.map((layer, i) => (
          <div 
            key={i} 
            className="p-3 rounded-lg border border-zinc-800 bg-zinc-900/50 hover:bg-zinc-800 transition-colors cursor-pointer"
            onMouseEnter={() => setActiveLayer(layer.name)}
            onMouseLeave={() => setActiveLayer(null)}
          >
            <div className="flex items-center gap-2 mb-1">
              <div className="w-3 h-3 rounded-full" style={{ backgroundColor: layer.color }}></div>
              <span className="text-xs font-medium text-zinc-200">{layer.name}</span>
            </div>
            <p className="text-[10px] text-zinc-400 leading-relaxed">
              {layer.desc}
            </p>
          </div>
        ))}
        <div className="mt-auto pt-4 border-t border-zinc-800">
          <p className="text-[10px] text-zinc-500">
            <strong>Note:</strong> In BRT, the classical singularity is replaced by a finite, regular central core. Time compression (T^c) remains finite, and coherence (C_e) is preserved.
          </p>
        </div>
      </div>
    </div>
  );
}
