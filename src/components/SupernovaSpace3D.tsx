import React, { useRef } from 'react';
import { Canvas, useFrame } from '@react-three/fiber';
import * as THREE from 'three';

function GlobeModel() {
  const groupRef = useRef<THREE.Group>(null);

  // Generate particle surface nodes
  const particleCount = 450;
  const [positions, colors] = React.useMemo(() => {
    const pos = new Float32Array(particleCount * 3);
    const col = new Float32Array(particleCount * 3);
    const colorCyan = new THREE.Color('#22d3ee');
    const colorIndigo = new THREE.Color('#c084fc');

    for (let i = 0; i < particleCount; i++) {
      const phi = Math.acos(-1 + (2 * i) / particleCount);
      const theta = Math.sqrt(particleCount * Math.PI) * phi;
      const radius = 1.5;

      const x = radius * Math.cos(theta) * Math.sin(phi);
      const y = radius * Math.sin(theta) * Math.sin(phi);
      const z = radius * Math.cos(phi);

      pos[i * 3] = x;
      pos[i * 3 + 1] = y;
      pos[i * 3 + 2] = z;

      const mixedColor = i % 2 === 0 ? colorCyan : colorIndigo;
      col[i * 3] = mixedColor.r;
      col[i * 3 + 1] = mixedColor.g;
      col[i * 3 + 2] = mixedColor.b;
    }
    return [pos, col];
  }, []);

  useFrame((state) => {
    const scrollY = window.scrollY;
    const maxScroll = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
    const progress = Math.max(0, Math.min(1, scrollY / maxScroll));

    if (groupRef.current) {
      groupRef.current.rotation.y = progress * Math.PI * 2 + state.clock.getElapsedTime() * 0.08;
      groupRef.current.rotation.x = Math.sin(progress * Math.PI) * 0.2;
    }
  });

  return (
    <group ref={groupRef}>
      {/* Holographic Wireframe Sphere */}
      <mesh>
        <sphereGeometry args={[1.5, 32, 24]} />
        <meshBasicMaterial
          color="#22d3ee"
          wireframe
          transparent
          opacity={0.22}
        />
      </mesh>

      {/* Inner Glowing Core */}
      <mesh>
        <sphereGeometry args={[1.42, 16, 16]} />
        <meshBasicMaterial
          color="#c084fc"
          transparent
          opacity={0.12}
        />
      </mesh>

      {/* Twinkling Surface Nodes */}
      <points>
        <bufferGeometry>
          <bufferAttribute
            attach="attributes-position"
            args={[positions, 3]}
          />
          <bufferAttribute
            attach="attributes-color"
            args={[colors, 3]}
          />
        </bufferGeometry>
        <pointsMaterial
          size={0.05}
          vertexColors
          transparent
          opacity={0.85}
          blending={THREE.AdditiveBlending}
        />
      </points>
    </group>
  );
}

function CameraRig() {
  useFrame((state) => {
    const scrollY = window.scrollY;
    const maxScroll = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
    const progress = Math.max(0, Math.min(1, scrollY / maxScroll));

    // Zoom smoothly from camera.position.z = 4.6 at top scroll into 1.8 as user scrolls down
    const targetZ = 4.6 - progress * (4.6 - 1.8);
    const targetX = Math.sin(progress * Math.PI * 2) * 0.3;
    const targetY = Math.cos(progress * Math.PI) * 0.3;

    state.camera.position.x += (targetX - state.camera.position.x) * 0.06;
    state.camera.position.y += (targetY - state.camera.position.y) * 0.06;
    state.camera.position.z += (targetZ - state.camera.position.z) * 0.06;
    state.camera.lookAt(0, 0, 0);
  });

  return null;
}

export const SupernovaSpace3D: React.FC = React.memo(() => {
  return (
    <div
      style={{
        position: 'fixed',
        top: 0,
        left: 0,
        width: '100vw',
        height: '100vh',
        zIndex: 0,
        pointerEvents: 'none',
        overflow: 'hidden',
      }}
    >
      <Canvas
        dpr={1}
        gl={{ antialias: false, powerPreference: 'high-performance' }}
        camera={{ position: [0, 0, 4.6], fov: 45 }}
      >
        <ambientLight intensity={1.5} />
        <GlobeModel />
        <CameraRig />
      </Canvas>
    </div>
  );
});

export default SupernovaSpace3D;
