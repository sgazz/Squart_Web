import React from 'react';
import { Link } from 'react-router-dom';

const HomePage: React.FC = () => {
  return (
    <div className="ui-overlay">
      <div style={{
        position: 'absolute',
        top: '50%',
        left: '50%',
        transform: 'translate(-50%, -50%)',
        textAlign: 'center',
        color: 'white',
        zIndex: 1001
      }}>
        <h1 style={{ fontSize: '3rem', marginBottom: '2rem', fontWeight: 'bold' }}>
          🎮 SquartThree
        </h1>
        <p style={{ fontSize: '1.2rem', marginBottom: '3rem', opacity: 0.9 }}>
          3D Multiplayer Strategy Game
        </p>
        <div style={{ display: 'flex', gap: '1rem', justifyContent: 'center', flexWrap: 'wrap' }}>
          <Link to="/login" className="btn">
            Login
          </Link>
          <Link to="/register" className="btn btn-secondary">
            Register
          </Link>
          <Link to="/lobby" className="btn">
            Quick Play
          </Link>
        </div>
      </div>
    </div>
  );
};

export default HomePage;
