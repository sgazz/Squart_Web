import React from 'react';
import { Link, useLocation } from 'react-router-dom';

const Layout: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const location = useLocation();

  return (
    <div style={{ height: '100vh', width: '100vw', position: 'relative' }}>
      {children}
      
      {/* Navigation */}
      {location.pathname !== '/' && (
        <div style={{
          position: 'fixed',
          top: '20px',
          left: '20px',
          zIndex: 1002
        }}>
          <Link to="/" className="btn btn-secondary">
            ← Home
          </Link>
        </div>
      )}
    </div>
  );
};

export default Layout;
