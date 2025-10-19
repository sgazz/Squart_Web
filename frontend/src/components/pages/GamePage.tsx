import React, { useEffect, useRef } from 'react';
import { useParams } from 'react-router-dom';
import * as THREE from 'three';

const GamePage: React.FC = () => {
  const { roomId } = useParams<{ roomId: string }>();
  console.log('Game room ID:', roomId);
  const mountRef = useRef<HTMLDivElement>(null);
  const sceneRef = useRef<THREE.Scene | null>(null);
  const rendererRef = useRef<THREE.WebGLRenderer | null>(null);

  useEffect(() => {
    if (!mountRef.current) return;

    // Create scene
    const scene = new THREE.Scene();
    scene.background = new THREE.Color(0x87CEEB); // Sky blue
    sceneRef.current = scene;

    // Create camera
    const camera = new THREE.PerspectiveCamera(75, window.innerWidth / window.innerHeight, 0.1, 1000);
    camera.position.set(0, 10, 15);
    camera.lookAt(0, 0, 0);

    // Create renderer
    const renderer = new THREE.WebGLRenderer({ antialias: true });
    renderer.setSize(window.innerWidth, window.innerHeight);
    renderer.shadowMap.enabled = true;
    renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    rendererRef.current = renderer;
    mountRef.current.appendChild(renderer.domElement);

    // Add lighting
    const ambientLight = new THREE.AmbientLight(0x404040, 0.6);
    scene.add(ambientLight);

    const directionalLight = new THREE.DirectionalLight(0xffffff, 0.8);
    directionalLight.position.set(10, 10, 5);
    directionalLight.castShadow = true;
    scene.add(directionalLight);

    // Create game board
    const boardGroup = new THREE.Group();
    
    // Create board base
    const boardGeometry = new THREE.PlaneGeometry(14, 14);
    const boardMaterial = new THREE.MeshLambertMaterial({ color: 0x8b4513 });
    const board = new THREE.Mesh(boardGeometry, boardMaterial);
    board.rotation.x = -Math.PI / 2;
    board.receiveShadow = true;
    boardGroup.add(board);

    // Create grid cells
    for (let x = 0; x < 7; x++) {
      for (let z = 0; z < 7; z++) {
        const cellGeometry = new THREE.BoxGeometry(1.8, 0.1, 1.8);
        const cellMaterial = new THREE.MeshLambertMaterial({ color: 0xecf0f1 });
        const cell = new THREE.Mesh(cellGeometry, cellMaterial);
        cell.position.set((x - 3) * 2, 0.05, (z - 3) * 2);
        cell.userData = { x, z, type: 'empty' };
        cell.castShadow = true;
        cell.receiveShadow = true;
        boardGroup.add(cell);
      }
    }

    scene.add(boardGroup);

    // Animation loop
    const animate = () => {
      requestAnimationFrame(animate);
      renderer.render(scene, camera);
    };
    animate();

    // Handle window resize
    const handleResize = () => {
      if (renderer && camera) {
        camera.aspect = window.innerWidth / window.innerHeight;
        camera.updateProjectionMatrix();
        renderer.setSize(window.innerWidth, window.innerHeight);
      }
    };
    window.addEventListener('resize', handleResize);

    // Cleanup
    return () => {
      window.removeEventListener('resize', handleResize);
      if (mountRef.current && renderer.domElement) {
        mountRef.current.removeChild(renderer.domElement);
      }
      renderer.dispose();
    };
  }, []);

  // Game state
  const gameState = {
    currentPlayer: 'player1' as const,
    board: Array(7).fill(null).map(() => Array(7).fill('empty')),
    gameStatus: 'active' as const
  };

  return (
    <div>
      {/* Three.js Canvas Container */}
      <div ref={mountRef} style={{ width: '100vw', height: '100vh' }} />
      
      {/* Game UI Overlay */}
      <div className="ui-overlay">
        <div className="game-ui">
          <div className="game-info">
            <div className="player-info">
              <div className="player-avatar">P1</div>
              <div>
                <div className="player-name">Player 1</div>
                <div className="player-rating">Rating: 1200</div>
              </div>
            </div>
            <div className="game-status">
              {gameState.currentPlayer === 'player1' ? 'Your Turn' : 'Waiting...'}
            </div>
            <div className="timer">5:00</div>
          </div>
          
          <div style={{ display: 'flex', gap: '1rem' }}>
            <button className="btn btn-secondary">Settings</button>
            <button className="btn btn-danger">Leave Game</button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default GamePage;
