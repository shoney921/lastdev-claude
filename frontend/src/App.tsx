import { Routes, Route } from 'react-router-dom'
import Layout from './components/ui/Layout'
import HomePage from './pages/HomePage'
import LoginPage from './pages/LoginPage'
import RegisterPage from './pages/RegisterPage'
import PostListPage from './pages/PostListPage'
import PostDetailPage from './pages/PostDetailPage'
import PostCreatePage from './pages/PostCreatePage'
import InterviewPage from './pages/InterviewPage'
import ProfilePage from './pages/ProfilePage'
import LeaderboardPage from './pages/LeaderboardPage'
import CardPage from './pages/CardPage'
import VerifyEmailPage from './pages/VerifyEmailPage'

function App() {
  return (
    <Routes>
      <Route path="/" element={<Layout />}>
        <Route index element={<HomePage />} />
        <Route path="login" element={<LoginPage />} />
        <Route path="register" element={<RegisterPage />} />
        <Route path="posts" element={<PostListPage />} />
        <Route path="posts/:id" element={<PostDetailPage />} />
        <Route path="posts/create" element={<PostCreatePage />} />
        <Route path="interview" element={<InterviewPage />} />
        <Route path="profile/:userId" element={<ProfilePage />} />
        <Route path="leaderboard" element={<LeaderboardPage />} />
        <Route path="cards/:slug" element={<CardPage />} />
        <Route path="verify-email" element={<VerifyEmailPage />} />
      </Route>
    </Routes>
  )
}

export default App
