import { useState } from 'react'
import { useNavigate, Link } from 'react-router-dom'
import { useMutation } from '@tanstack/react-query'
import { postApi } from '../services/api'
import { useAuthStore } from '../store/authStore'

const WRITING_MODES = [
  { value: 'ai_interview', label: 'AI 인터뷰', description: 'AI가 질문하며 경험을 정리해드립니다' },
  { value: 'free_writing', label: '자유 작성', description: 'Markdown으로 자유롭게 작성합니다' },
  { value: 'one_line', label: '한줄 교훈', description: '간단한 교훈 하나를 공유합니다' },
  { value: 'template', label: '템플릿', description: '구조화된 양식에 맞춰 작성합니다' },
]

const ANONYMITY_LEVELS = [
  { value: 'level_1', label: '공개', description: '작성자 이름이 표시됩니다' },
  { value: 'level_2', label: '반익명', description: '익명이지만 등급은 표시됩니다' },
  { value: 'level_3', label: '완전 익명', description: '모든 정보가 숨겨집니다' },
]

export default function PostCreatePage() {
  const navigate = useNavigate()
  const user = useAuthStore((state) => state.user)
  const [writingMode, setWritingMode] = useState('')
  const [title, setTitle] = useState('')
  const [content, setContent] = useState('')
  const [anonymityLevel, setAnonymityLevel] = useState('level_1')
  const [error, setError] = useState('')

  const createMutation = useMutation({
    mutationFn: () => postApi.create({
      title,
      content,
      writing_mode: writingMode,
      anonymity_level: anonymityLevel,
    }),
    onSuccess: (response) => {
      navigate(`/posts/${response.data.id}`)
    },
    onError: (err: unknown) => {
      const error = err as { response?: { data?: { detail?: string } } }
      setError(error.response?.data?.detail || '게시물 생성에 실패했습니다.')
    },
  })

  const publishMutation = useMutation({
    mutationFn: (postId: number) => postApi.publish(postId),
    onSuccess: (response) => {
      navigate(`/posts/${response.data.id}`)
    },
  })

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

  if (!writingMode) {
    return (
      <div className="max-w-2xl mx-auto">
        <h1 className="text-2xl font-bold mb-6">작성 방식 선택</h1>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {WRITING_MODES.map((mode) => (
            <button
              key={mode.value}
              onClick={() => {
                if (mode.value === 'ai_interview') {
                  navigate('/interview')
                } else {
                  setWritingMode(mode.value)
                }
              }}
              className="p-6 bg-white rounded-lg shadow-sm hover:shadow-md transition-shadow text-left"
            >
              <h3 className="font-semibold text-lg mb-2">{mode.label}</h3>
              <p className="text-gray-600 text-sm">{mode.description}</p>
            </button>
          ))}
        </div>
      </div>
    )
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setError('')

    if (!title.trim() || !content.trim()) {
      setError('제목과 내용을 입력해주세요.')
      return
    }

    const response = await createMutation.mutateAsync()
    await publishMutation.mutateAsync(response.data.id)
  }

  const getTemplate = () => {
    if (writingMode === 'template') {
      return `## 상황 (Context)
어떤 회사/프로젝트에서 일어난 일인가요?

## 문제 (Problem)
어떤 위기/문제가 발생했나요?

## 해결 (Solution)
어떻게 해결했나요?

## 결과 (Result)
결과는 어땠나요?

## 교훈 (Lesson)
이 경험에서 배운 점은 무엇인가요?`
    }
    return ''
  }

  return (
    <div className="max-w-3xl mx-auto">
      <h1 className="text-2xl font-bold mb-6">
        {writingMode === 'one_line' ? '한줄 교훈' : '경험 공유하기'}
      </h1>

      <form onSubmit={handleSubmit} className="space-y-6">
        {error && (
          <div className="bg-red-50 text-red-600 p-3 rounded-lg text-sm">
            {error}
          </div>
        )}

        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">
            제목
          </label>
          <input
            type="text"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            className="w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
            placeholder={writingMode === 'one_line' ? '한줄 교훈을 입력하세요' : '제목을 입력하세요'}
            required
          />
        </div>

        {writingMode !== 'one_line' && (
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              내용 (Markdown 지원)
            </label>
            <textarea
              value={content || getTemplate()}
              onChange={(e) => setContent(e.target.value)}
              className="w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent h-96 font-mono"
              placeholder="경험을 공유해주세요..."
              required
            />
          </div>
        )}

        {writingMode === 'one_line' && (
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              추가 설명 (선택)
            </label>
            <textarea
              value={content}
              onChange={(e) => setContent(e.target.value)}
              className="w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent h-32"
              placeholder="교훈에 대한 간단한 배경을 설명해주세요..."
            />
          </div>
        )}

        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            익명성 레벨
          </label>
          <div className="space-y-2">
            {ANONYMITY_LEVELS.map((level) => (
              <label key={level.value} className="flex items-center gap-3">
                <input
                  type="radio"
                  name="anonymity"
                  value={level.value}
                  checked={anonymityLevel === level.value}
                  onChange={(e) => setAnonymityLevel(e.target.value)}
                  className="text-primary-600"
                />
                <span>
                  <strong>{level.label}</strong>
                  <span className="text-gray-500 text-sm ml-2">{level.description}</span>
                </span>
              </label>
            ))}
          </div>
        </div>

        <div className="flex gap-4">
          <button
            type="button"
            onClick={() => setWritingMode('')}
            className="px-6 py-2 border rounded-lg hover:bg-gray-50"
          >
            뒤로
          </button>
          <button
            type="submit"
            disabled={createMutation.isPending || publishMutation.isPending}
            className="flex-1 bg-primary-600 text-white py-2 rounded-lg hover:bg-primary-700 disabled:opacity-50"
          >
            {createMutation.isPending || publishMutation.isPending ? '게시 중...' : '게시하기'}
          </button>
        </div>
      </form>
    </div>
  )
}
