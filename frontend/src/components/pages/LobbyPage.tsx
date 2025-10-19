import React, { useState } from 'react';
import { Link } from 'react-router-dom';

const LobbyPage: React.FC = () => {
  const [rooms] = useState([
    { id: '1', name: 'Quick Match', players: 1, maxPlayers: 2, isPrivate: false },
    { id: '2', name: 'Tournament Room', players: 0, maxPlayers: 2, isPrivate: false },
    { id: '3', name: 'Private Game', players: 1, maxPlayers: 2, isPrivate: true },
  ]);

  const [showCreateRoom, setShowCreateRoom] = useState(false);
  const [newRoomName, setNewRoomName] = useState('');

  const handleCreateRoom = () => {
    if (newRoomName.trim()) {
      console.log('Creating room:', newRoomName);
      // TODO: Implement room creation
      setShowCreateRoom(false);
      setNewRoomName('');
    }
  };

  return (
    <div className="ui-overlay">
      <div style={{
        position: 'absolute',
        top: '20px',
        left: '20px',
        right: '20px',
        background: 'rgba(0, 0, 0, 0.8)',
        padding: '2rem',
        borderRadius: '10px',
        backdropFilter: 'blur(10px)',
        border: '1px solid rgba(255, 255, 255, 0.1)',
        maxHeight: '80vh',
        overflowY: 'auto'
      }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '2rem' }}>
          <h2 style={{ color: 'white', margin: 0 }}>Game Lobby</h2>
          <button 
            className="btn"
            onClick={() => setShowCreateRoom(!showCreateRoom)}
          >
            {showCreateRoom ? 'Cancel' : 'Create Room'}
          </button>
        </div>

        {showCreateRoom && (
          <div style={{ marginBottom: '2rem', padding: '1rem', background: 'rgba(255, 255, 255, 0.1)', borderRadius: '8px' }}>
            <h3 style={{ color: 'white', marginBottom: '1rem' }}>Create New Room</h3>
            <div className="form-group">
              <label className="form-label">Room Name</label>
              <input
                type="text"
                className="form-input"
                value={newRoomName}
                onChange={(e) => setNewRoomName(e.target.value)}
                placeholder="Enter room name"
              />
            </div>
            <button className="btn" onClick={handleCreateRoom} style={{ marginRight: '1rem' }}>
              Create
            </button>
            <button className="btn btn-secondary" onClick={() => setShowCreateRoom(false)}>
              Cancel
            </button>
          </div>
        )}

        <div>
          <h3 style={{ color: 'white', marginBottom: '1rem' }}>Available Rooms</h3>
          {rooms.map(room => (
            <div key={room.id} style={{
              display: 'flex',
              justifyContent: 'space-between',
              alignItems: 'center',
              padding: '1rem',
              marginBottom: '0.5rem',
              background: 'rgba(255, 255, 255, 0.1)',
              borderRadius: '8px',
              border: '1px solid rgba(255, 255, 255, 0.1)'
            }}>
              <div>
                <div style={{ color: 'white', fontWeight: 'bold' }}>{room.name}</div>
                <div style={{ color: '#ccc', fontSize: '0.9rem' }}>
                  {room.players}/{room.maxPlayers} players
                  {room.isPrivate && ' • Private'}
                </div>
              </div>
              <Link to={`/game/${room.id}`} className="btn">
                Join
              </Link>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

export default LobbyPage;
