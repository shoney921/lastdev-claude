import { useParams, Link } from 'react-router-dom'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import ReactMarkdown from 'react-markdown'
import { postApi, cardApi } from '../services/api'
import { useAuthStore } from '../store/authStore'
import type { Post } from '../types'

export default function PostDetailPage() {
  const { id } = useParams<{ id: string }>()
  const user = useAuthStore((state) => state.user)
  const queryClient = useQueryClient()

  const { data, isLoading } = useQuery<{ data: Post }>({
    queryKey: ['post', id],
    queryFn: () => postApi.get(Number(id)),
    enabled: !!id,
  })

  const helpfulMutation = useMutation({
    mutationFn: () => postApi.markHelpful(Number(id)),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['post', id] })
    },
  })

  const generateCardMutation = useMutation({
    mutationFn: () => cardApi.generate(Number(id)),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['post', id] })
    },
  })

  if (isLoading) {
    return <div className="text-center py-8">로딩 중...</div>
  }

  const post = data?.data
  if (!post) {
    return <div className="text-center py-8">게시물을 찾을 수 없습니다.</div>
  }

  const isAuthor = user?.id === post.author?.id

  return (
    <div className="max-w-3xl mx-auto">
      <article className="bg-white rounded-lg shadow-sm p-8">
        <header className="mb-6">
          <h1 className="text-2xl font-bold mb-4">{post.title}</h1>
          <div className="flex justify-between items-center text-sm text-gray-500">
            <div className="flex items-center gap-4">
              <span>{post.author?.username || '익명'}</span>
              {post.author?.level && (
                <span className="px-2 py-1 bg-gray-100 rounded text-xs">
                  {post.author.level}
                </span>
              )}
            </div>
            <div className="flex items-center gap-4">
              <span>{new Date(post.created_at).toLocaleDateString('ko-KR')}</span>
              <span>조회 {post.view_count}</span>
            </div>
          </div>
        </header>

        {post.ai_analysis && (
          <div className="bg-gray-50 p-4 rounded-lg mb-6">
            <h3 className="font-semibold mb-3">AI 분석 결과</h3>
            <div className="grid grid-cols-2 gap-4 text-sm">
              {post.ai_analysis.company_size && (
                <div>
                  <span className="text-gray-500">회사 규모:</span>{' '}
                  {post.ai_analysis.company_size}
                </div>
              )}
              {post.ai_analysis.industry && (
                <div>
                  <span className="text-gray-500">산업:</span>{' '}
                  {post.ai_analysis.industry}
                </div>
              )}
              {post.ai_analysis.outcome && (
                <div>
                  <span className="text-gray-500">결과:</span>{' '}
                  {post.ai_analysis.outcome}
                </div>
              )}
            </div>
            {post.ai_analysis.tech_stack?.length > 0 && (
              <div className="mt-3">
                <span className="text-gray-500 text-sm">기술 스택:</span>
                <div className="flex flex-wrap gap-2 mt-1">
                  {post.ai_analysis.tech_stack.map((tech) => (
                    <span key={tech} className="px-2 py-1 bg-blue-100 text-blue-700 text-xs rounded">
                      {tech}
                    </span>
                  ))}
                </div>
              </div>
            )}
            {post.ai_analysis.crisis_types?.length > 0 && (
              <div className="mt-3">
                <span className="text-gray-500 text-sm">위기 유형:</span>
                <div className="flex flex-wrap gap-2 mt-1">
                  {post.ai_analysis.crisis_types.map((type) => (
                    <span key={type} className="px-2 py-1 bg-red-100 text-red-700 text-xs rounded">
                      {type.replace('_', ' ')}
                    </span>
                  ))}
                </div>
              </div>
            )}
            {post.ai_analysis.lesson_summary && (
              <div className="mt-3 p-3 bg-yellow-50 rounded">
                <span className="text-yellow-800 font-medium">핵심 교훈:</span>
                <p className="text-yellow-700 mt-1">{post.ai_analysis.lesson_summary}</p>
              </div>
            )}
          </div>
        )}

        <div className="prose max-w-none">
          <ReactMarkdown>{post.content}</ReactMarkdown>
        </div>

        <footer className="mt-8 pt-6 border-t">
          <div className="flex justify-between items-center">
            <div className="flex gap-4">
              <button
                onClick={() => helpfulMutation.mutate()}
                disabled={!user || helpfulMutation.isPending}
                className="flex items-center gap-2 px-4 py-2 border rounded-lg hover:bg-gray-50 disabled:opacity-50"
              >
                <span>도움됐어요</span>
                <span className="font-semibold">{post.helpful_count}</span>
              </button>
              {post.has_card ? (
                <Link
                  to={`/cards/${post.id}`}
                  className="px-4 py-2 border rounded-lg hover:bg-gray-50"
                >
                  Case Study 카드 보기
                </Link>
              ) : isAuthor && (
                <button
                  onClick={() => generateCardMutation.mutate()}
                  disabled={generateCardMutation.isPending}
                  className="px-4 py-2 border rounded-lg hover:bg-gray-50 disabled:opacity-50"
                >
                  {generateCardMutation.isPending ? '생성 중...' : 'Case Study 카드 생성'}
                </button>
              )}
            </div>
            <div className="flex gap-2">
              <button
                onClick={() => {
                  navigator.clipboard.writeText(window.location.href)
                  alert('링크가 복사되었습니다.')
                }}
                className="px-4 py-2 text-gray-600 hover:text-gray-800"
              >
                공유
              </button>
            </div>
          </div>
        </footer>
      </article>
    </div>
  )
}
