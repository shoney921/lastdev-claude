import { useState } from 'react'
import { useQuery } from '@tanstack/react-query'
import { Link } from 'react-router-dom'
import { postApi } from '../services/api'
import type { Post, PostListResponse } from '../types'

const TECH_STACKS = ['Python', 'JavaScript', 'TypeScript', 'Java', 'Go', 'Rust', 'React', 'Node.js', 'Django', 'FastAPI']
const CRISIS_TYPES = ['데이터_손실', '서비스_장애', '보안_침해', '기술_부채', '팀_갈등', '일정_지연', '성능_문제']
const COMPANY_SIZES = ['startup', 'small', 'medium', 'large', 'enterprise']

export default function PostListPage() {
  const [page, setPage] = useState(1)
  const [techStack, setTechStack] = useState('')
  const [crisisType, setCrisisType] = useState('')
  const [companySize, setCompanySize] = useState('')
  const [search, setSearch] = useState('')

  const { data, isLoading } = useQuery<{ data: PostListResponse }>({
    queryKey: ['posts', page, techStack, crisisType, companySize, search],
    queryFn: () => postApi.list({
      page,
      page_size: 20,
      tech_stack: techStack || undefined,
      crisis_type: crisisType || undefined,
      company_size: companySize || undefined,
      search: search || undefined,
    }),
  })

  const posts = data?.data.posts || []
  const total = data?.data.total || 0
  const totalPages = Math.ceil(total / 20)

  return (
    <div>
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-2xl font-bold">사례 탐색</h1>
        <Link
          to="/posts/create"
          className="bg-primary-600 text-white px-4 py-2 rounded-lg hover:bg-primary-700"
        >
          경험 공유하기
        </Link>
      </div>

      <div className="bg-white p-4 rounded-lg shadow-sm mb-6">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          <input
            type="text"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder="검색..."
            className="px-4 py-2 border rounded-lg"
          />
          <select
            value={techStack}
            onChange={(e) => setTechStack(e.target.value)}
            className="px-4 py-2 border rounded-lg"
          >
            <option value="">기술 스택</option>
            {TECH_STACKS.map((tech) => (
              <option key={tech} value={tech}>{tech}</option>
            ))}
          </select>
          <select
            value={crisisType}
            onChange={(e) => setCrisisType(e.target.value)}
            className="px-4 py-2 border rounded-lg"
          >
            <option value="">위기 유형</option>
            {CRISIS_TYPES.map((type) => (
              <option key={type} value={type}>{type.replace('_', ' ')}</option>
            ))}
          </select>
          <select
            value={companySize}
            onChange={(e) => setCompanySize(e.target.value)}
            className="px-4 py-2 border rounded-lg"
          >
            <option value="">회사 규모</option>
            {COMPANY_SIZES.map((size) => (
              <option key={size} value={size}>{size}</option>
            ))}
          </select>
        </div>
      </div>

      {isLoading ? (
        <div className="text-center py-8">로딩 중...</div>
      ) : posts.length === 0 ? (
        <div className="text-center py-8 text-gray-500">
          게시물이 없습니다.
        </div>
      ) : (
        <div className="space-y-4">
          {posts.map((post: Post) => (
            <Link
              key={post.id}
              to={`/posts/${post.id}`}
              className="block bg-white p-6 rounded-lg shadow-sm hover:shadow-md transition-shadow"
            >
              <div className="flex justify-between items-start">
                <div className="flex-1">
                  <h2 className="text-lg font-semibold mb-2">{post.title}</h2>
                  <p className="text-gray-600 text-sm line-clamp-2 mb-3">
                    {post.content.substring(0, 200)}...
                  </p>
                  <div className="flex flex-wrap gap-2">
                    {post.ai_analysis?.tech_stack?.slice(0, 3).map((tech) => (
                      <span key={tech} className="px-2 py-1 bg-blue-100 text-blue-700 text-xs rounded">
                        {tech}
                      </span>
                    ))}
                    {post.ai_analysis?.crisis_types?.slice(0, 2).map((type) => (
                      <span key={type} className="px-2 py-1 bg-red-100 text-red-700 text-xs rounded">
                        {type.replace('_', ' ')}
                      </span>
                    ))}
                  </div>
                </div>
                <div className="text-right ml-4">
                  <div className="text-sm text-gray-500">
                    {post.author?.username || '익명'}
                  </div>
                  <div className="text-sm text-gray-400">
                    {new Date(post.created_at).toLocaleDateString('ko-KR')}
                  </div>
                  <div className="mt-2 flex gap-2 justify-end text-sm text-gray-500">
                    <span>조회 {post.view_count}</span>
                    <span>도움 {post.helpful_count}</span>
                  </div>
                </div>
              </div>
            </Link>
          ))}
        </div>
      )}

      {totalPages > 1 && (
        <div className="flex justify-center gap-2 mt-8">
          <button
            onClick={() => setPage(Math.max(1, page - 1))}
            disabled={page === 1}
            className="px-4 py-2 border rounded-lg disabled:opacity-50"
          >
            이전
          </button>
          <span className="px-4 py-2">
            {page} / {totalPages}
          </span>
          <button
            onClick={() => setPage(Math.min(totalPages, page + 1))}
            disabled={page === totalPages}
            className="px-4 py-2 border rounded-lg disabled:opacity-50"
          >
            다음
          </button>
        </div>
      )}
    </div>
  )
}
