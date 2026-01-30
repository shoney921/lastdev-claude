import { useState } from 'react'
import { useMutation } from '@tanstack/react-query'
import { useNavigate } from 'react-router-dom'
import { interviewApi } from '../../services/api'
import type { InterviewSession, InterviewMessage } from '../../types'

export default function InterviewChat() {
  const navigate = useNavigate()
  const [session, setSession] = useState<InterviewSession | null>(null)
  const [input, setInput] = useState('')
  const [title, setTitle] = useState('')
  const [anonymityLevel, setAnonymityLevel] = useState('level_1')

  const startMutation = useMutation({
    mutationFn: (topic?: string) => interviewApi.start(topic),
    onSuccess: (response) => {
      setSession(response.data)
    },
  })

  const respondMutation = useMutation({
    mutationFn: ({ sessionId, response }: { sessionId: string; response: string }) =>
      interviewApi.respond(sessionId, response),
    onSuccess: (response) => {
      setSession(response.data)
      setInput('')
    },
  })

  const generateMutation = useMutation({
    mutationFn: () =>
      interviewApi.generate(session!.session_id, title || undefined, anonymityLevel),
    onSuccess: (response) => {
      navigate(`/posts/${response.data.post_id}`)
    },
  })

  const handleSend = () => {
    if (!input.trim() || !session) return
    respondMutation.mutate({ sessionId: session.session_id, response: input })
  }

  if (!session) {
    return (
      <div className="max-w-2xl mx-auto">
        <div className="bg-white p-8 rounded-lg shadow-sm text-center">
          <h2 className="text-xl font-semibold mb-4">AI 인터뷰 시작하기</h2>
          <p className="text-gray-600 mb-6">
            AI가 질문을 통해 당신의 개발 위기 경험을 체계적으로 정리해드립니다.
            총 5단계 인터뷰를 진행합니다.
          </p>
          <button
            onClick={() => startMutation.mutate()}
            disabled={startMutation.isPending}
            className="bg-primary-600 text-white px-6 py-3 rounded-lg hover:bg-primary-700 disabled:opacity-50"
          >
            {startMutation.isPending ? '시작 중...' : '인터뷰 시작'}
          </button>
        </div>
      </div>
    )
  }

  return (
    <div className="max-w-2xl mx-auto">
      <div className="bg-white rounded-lg shadow-sm">
        <div className="border-b p-4">
          <div className="flex justify-between items-center">
            <h2 className="font-semibold">AI 인터뷰</h2>
            <span className="text-sm text-gray-500">
              {session.current_stage} / {session.total_stages} 단계
            </span>
          </div>
          <div className="mt-2 bg-gray-200 rounded-full h-2">
            <div
              className="bg-primary-600 h-2 rounded-full transition-all"
              style={{ width: `${(session.current_stage / session.total_stages) * 100}%` }}
            />
          </div>
        </div>

        <div className="h-96 overflow-y-auto p-4 space-y-4">
          {session.messages.map((msg: InterviewMessage, idx: number) => (
            <div
              key={idx}
              className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}
            >
              <div
                className={`max-w-[80%] p-3 rounded-lg ${
                  msg.role === 'user'
                    ? 'bg-primary-600 text-white'
                    : 'bg-gray-100 text-gray-800'
                }`}
              >
                {msg.content}
              </div>
            </div>
          ))}
          {respondMutation.isPending && (
            <div className="flex justify-start">
              <div className="bg-gray-100 text-gray-800 p-3 rounded-lg">
                AI가 생각 중...
              </div>
            </div>
          )}
        </div>

        {session.is_complete ? (
          <div className="border-t p-4 space-y-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                글 제목
              </label>
              <input
                type="text"
                value={title}
                onChange={(e) => setTitle(e.target.value)}
                className="w-full px-4 py-2 border rounded-lg"
                placeholder="제목을 입력하세요 (선택)"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                익명성 레벨
              </label>
              <select
                value={anonymityLevel}
                onChange={(e) => setAnonymityLevel(e.target.value)}
                className="w-full px-4 py-2 border rounded-lg"
              >
                <option value="level_1">공개 (작성자 표시)</option>
                <option value="level_2">반익명 (익명 + 등급 표시)</option>
                <option value="level_3">완전 익명</option>
              </select>
            </div>
            <button
              onClick={() => generateMutation.mutate()}
              disabled={generateMutation.isPending}
              className="w-full bg-primary-600 text-white py-2 rounded-lg hover:bg-primary-700 disabled:opacity-50"
            >
              {generateMutation.isPending ? '글 생성 중...' : '글 생성하기'}
            </button>
          </div>
        ) : (
          <div className="border-t p-4">
            <div className="flex gap-2">
              <input
                type="text"
                value={input}
                onChange={(e) => setInput(e.target.value)}
                onKeyPress={(e) => e.key === 'Enter' && handleSend()}
                className="flex-1 px-4 py-2 border rounded-lg"
                placeholder="답변을 입력하세요..."
                disabled={respondMutation.isPending}
              />
              <button
                onClick={handleSend}
                disabled={!input.trim() || respondMutation.isPending}
                className="bg-primary-600 text-white px-4 py-2 rounded-lg hover:bg-primary-700 disabled:opacity-50"
              >
                전송
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  )
}
