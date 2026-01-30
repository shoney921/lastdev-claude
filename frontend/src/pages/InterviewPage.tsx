import InterviewChat from '../components/interview/InterviewChat'
import { useAuthStore } from '../store/authStore'
import { Link } from 'react-router-dom'

export default function InterviewPage() {
  const user = useAuthStore((state) => state.user)

  if (!user) {
    return (
      <div className="text-center py-16">
        <h2 className="text-xl font-semibold mb-4">로그인이 필요합니다</h2>
        <Link to="/login" className="text-primary-600 hover:underline">
          로그인하기
        </Link>
      </div>
    )
  }

  return (
    <div>
      <h1 className="text-2xl font-bold mb-6">AI 인터뷰</h1>
      <InterviewChat />
    </div>
  )
}
