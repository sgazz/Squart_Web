import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'

// Pages
import HomePage from './components/pages/HomePage'
import GamePage from './components/pages/GamePage'
import LoginPage from './components/pages/LoginPage'
import RegisterPage from './components/pages/RegisterPage'
import LobbyPage from './components/pages/LobbyPage'

// Layout
import Layout from './components/layout/Layout'

function App() {
  return (
    <Router>
      <Layout>
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/login" element={<LoginPage />} />
          <Route path="/register" element={<RegisterPage />} />
          <Route path="/lobby" element={<LobbyPage />} />
          <Route path="/game/:roomId" element={<GamePage />} />
        </Routes>
      </Layout>
    </Router>
  )
}

export default App
