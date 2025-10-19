import React, { useEffect, useRef, useState } from 'react';
import { useParams } from 'react-router-dom';

const GamePage: React.FC = () => {
  const { roomId } = useParams<{ roomId: string }>();
  const [gameState, setGameState] = useState({
    currentPlayer: 'player1',
    board: Array(7).fill(null).map(() => Array(7).fill('empty')),
    gameStatus: 'active'
  });
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    // Simulate loading
    const timer = setTimeout(() => {
      setIsLoading(false);
    }, 1000);

    return () => clearTimeout(timer);
  }, []);

  if (isLoading) {
    return (
      <div className="ui-overlay">
        <div style={{
          position: 'absolute',
          top: '50%',
          left: '50%',
          transform: 'translate(-50%, -50%)',
          textAlign: 'center',
          color: 'white'
        }}>
          <div className="spinner"></div>
          <div>Loading game...</div>
        </div>
      </div>
    );
  }

  return (
    <div>
      {/* Game Board Container */}
      <div style={{
        width: '100vw',
        height: '100vh',
        background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center'
      }}>
        <div style={{
          background: 'rgba(255, 255, 255, 0.1)',
          padding: '2rem',
          borderRadius: '10px',
          backdropFilter: 'blur(10px)',
          border: '1px solid rgba(255, 255, 255, 0.2)',
          textAlign: 'center',
          color: 'white'
        }}>
          <h2>🎮 SquartThree Game</h2>
          <p>Room: {roomId}</p>
          <p>Current Player: {gameState.currentPlayer}</p>
          <p>Status: {gameState.gameStatus}</p>
          
          {/* Simple board representation */}
          <div style={{ margin: '2rem 0' }}>
            <h3>Game Board (7x7)</h3>
            <div style={{
              display: 'grid',
              gridTemplateColumns: 'repeat(7, 1fr)',
              gap: '2px',
              maxWidth: '300px',
              margin: '0 auto'
            }}>
              {gameState.board.map((row, y) =>
                row.map((cell, x) => (
                  <div
                    key={`${x}-${y}`}
                    style={{
                      width: '30px',
                      height: '30px',
                      background: cell === 'empty' ? '#ecf0f1' : '#2c3e50',
                      border: '1px solid #bdc3c7',
                      cursor: 'pointer',
                      display: 'flex',
                      alignItems: 'center',
                      justifyContent: 'center',
                      fontSize: '12px'
                    }}
                    onClick={() => console.log(`Clicked cell: ${x}, ${y}`)}
                  >
                    {cell === 'empty' ? '.' : 'X'}
                  </div>
                ))
              )}
            </div>
          </div>
          
          <div style={{ display: 'flex', gap: '1rem', justifyContent: 'center' }}>
            <button className="btn">Make Move</button>
            <button className="btn btn-secondary">Settings</button>
            <button className="btn btn-danger">Leave Game</button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default GamePage;
