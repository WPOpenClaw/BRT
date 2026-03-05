/**
 * CinematicController — drives Three.js camera along genesis_animation.json keyframes
 * and captures frames for video export.
 *
 * Usage in GenesisGeometryTab:
 *   import CinematicController from '../../video/CinematicController';
 *   <Canvas ...>
 *     <CinematicController playing={isPlaying} onFrame={handleFrame} />
 *   </Canvas>
 *
 * Frame capture: each frame is emitted as a Blob via onFrame callback.
 * For browser recording, use MediaRecorder on the canvas stream instead:
 *   canvas.captureStream(60) -> MediaRecorder -> webm
 */

import { useRef, useEffect, useCallback } from 'react';
import { useThree, useFrame } from '@react-three/fiber';
import * as THREE from 'three';
import animationData from './genesis_animation.json';

// ─── Types ─────────────────────────────────────────────────────────
interface Keyframe {
  time: number;
  camera: { position: number[]; lookAt: number[]; fov: number };
  overlay?: { title: string; subtitle: string; fade: string; duration: number };
  marker?: { label: string; position: number[]; scale: number; color: string; log10_m: number };
}

interface Act {
  act: number;
  name: string;
  time_range: [number, number];
  keyframes: Keyframe[];
}

interface CinematicControllerProps {
  playing: boolean;
  speed?: number;           // playback speed multiplier (default 1)
  onTimeUpdate?: (time: number, act: string, overlay: { title: string; subtitle: string } | null) => void;
  onComplete?: () => void;
}

// ─── Interpolation ─────────────────────────────────────────────────
function lerpVec3(a: number[], b: number[], t: number): THREE.Vector3 {
  return new THREE.Vector3(
    a[0] + (b[0] - a[0]) * t,
    a[1] + (b[1] - a[1]) * t,
    a[2] + (b[2] - a[2]) * t,
  );
}

function smoothstep(t: number): number {
  t = Math.max(0, Math.min(1, t));
  return t * t * (3 - 2 * t);
}

function findKeyframePair(acts: Act[], time: number): { kfA: Keyframe; kfB: Keyframe; t: number } | null {
  // Flatten all keyframes, find the pair bracketing `time`
  const allKfs: Keyframe[] = [];
  for (const act of acts) {
    for (const kf of act.keyframes) {
      allKfs.push(kf);
    }
  }
  allKfs.sort((a, b) => a.time - b.time);

  if (allKfs.length === 0) return null;
  if (time <= allKfs[0].time) return { kfA: allKfs[0], kfB: allKfs[0], t: 0 };
  if (time >= allKfs[allKfs.length - 1].time) {
    const last = allKfs[allKfs.length - 1];
    return { kfA: last, kfB: last, t: 1 };
  }

  for (let i = 0; i < allKfs.length - 1; i++) {
    if (time >= allKfs[i].time && time < allKfs[i + 1].time) {
      const span = allKfs[i + 1].time - allKfs[i].time;
      const t = span > 0 ? (time - allKfs[i].time) / span : 0;
      return { kfA: allKfs[i], kfB: allKfs[i + 1], t };
    }
  }
  return null;
}

function findCurrentAct(acts: Act[], time: number): string {
  for (const act of acts) {
    if (time >= act.time_range[0] && time < act.time_range[1]) return act.name;
  }
  return acts[acts.length - 1]?.name ?? '';
}

function findCurrentOverlay(acts: Act[], time: number): { title: string; subtitle: string } | null {
  const allKfs: Keyframe[] = [];
  for (const act of acts) {
    for (const kf of act.keyframes) {
      if (kf.overlay) allKfs.push(kf);
    }
  }
  allKfs.sort((a, b) => a.time - b.time);

  for (let i = allKfs.length - 1; i >= 0; i--) {
    const kf = allKfs[i];
    if (kf.overlay && time >= kf.time && time < kf.time + (kf.overlay.duration || 5)) {
      if (kf.overlay.title || kf.overlay.subtitle) {
        return { title: kf.overlay.title, subtitle: kf.overlay.subtitle };
      }
    }
  }
  return null;
}

// ─── Component ─────────────────────────────────────────────────────
export default function CinematicController({
  playing,
  speed = 1,
  onTimeUpdate,
  onComplete,
}: CinematicControllerProps) {
  const { camera } = useThree();
  const timeRef = useRef(0);
  const acts = (animationData as unknown as { acts: Act[] }).acts;
  const duration = (animationData as unknown as { duration_seconds: number }).duration_seconds;

  // Reset on play start
  useEffect(() => {
    if (playing) timeRef.current = 0;
  }, [playing]);

  useFrame((_, dt) => {
    if (!playing) return;

    timeRef.current += dt * speed;
    const t = timeRef.current;

    if (t >= duration) {
      onComplete?.();
      return;
    }

    // Interpolate camera
    const pair = findKeyframePair(acts, t);
    if (pair) {
      const s = smoothstep(pair.t);
      const pos = lerpVec3(pair.kfA.camera.position, pair.kfB.camera.position, s);
      const look = lerpVec3(pair.kfA.camera.lookAt, pair.kfB.camera.lookAt, s);
      const fov = pair.kfA.camera.fov + (pair.kfB.camera.fov - pair.kfA.camera.fov) * s;

      camera.position.copy(pos);
      camera.lookAt(look);
      if ((camera as THREE.PerspectiveCamera).fov !== undefined) {
        (camera as THREE.PerspectiveCamera).fov = fov;
        (camera as THREE.PerspectiveCamera).updateProjectionMatrix();
      }
    }

    // Emit time + overlay info
    if (onTimeUpdate) {
      const actName = findCurrentAct(acts, t);
      const overlay = findCurrentOverlay(acts, t);
      onTimeUpdate(t, actName, overlay);
    }
  });

  return null;
}


// ─── Canvas Recording Utility ──────────────────────────────────────
/**
 * Start recording a Three.js canvas as WebM video.
 *
 * Usage:
 *   const canvas = document.querySelector('canvas');
 *   const { stop } = startCanvasRecording(canvas, 60);
 *   // ... play animation ...
 *   const blob = await stop();
 *   // Download blob as .webm
 */
export function startCanvasRecording(
  canvas: HTMLCanvasElement,
  fps: number = 60,
): { stop: () => Promise<Blob> } {
  const stream = canvas.captureStream(fps);
  const chunks: BlobPart[] = [];
  const recorder = new MediaRecorder(stream, {
    mimeType: 'video/webm;codecs=vp9',
    videoBitsPerSecond: 20_000_000, // 20 Mbps for 4K
  });

  recorder.ondataavailable = (e) => {
    if (e.data.size > 0) chunks.push(e.data);
  };

  recorder.start();

  return {
    stop: () =>
      new Promise<Blob>((resolve) => {
        recorder.onstop = () => {
          resolve(new Blob(chunks, { type: 'video/webm' }));
        };
        recorder.stop();
      }),
  };
}


// ─── Download helper ───────────────────────────────────────────────
export function downloadBlob(blob: Blob, filename: string) {
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  a.click();
  URL.revokeObjectURL(url);
}
