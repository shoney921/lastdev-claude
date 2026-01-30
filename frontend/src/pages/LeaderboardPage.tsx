import { useState } from 'react'
import { useQuery } from '@tanstack/react-query'
import { Link } from 'react-router-dom'
import { leaderboardApi } from '../services/api'
import type { LeaderboardEntry, TechExpert, BestCase } from '../types'

const LEVEL_LABELS: Record<string, string> = {
  newcomer: 'Newcomer',
  survivor: 'Survivor',
  veteran: 'Veteran',
  crisis_master: 'Crisis Master',
  legend: 'Legend',
}

export default function LeaderboardPage() {
  const [period, setPeriod] = useState('all')
  const [category, setCategory] = useState('karma')

  const { data: leaderboardData, isLoading } = useQuery<{
    data: {
      period: string
      category: string
      leaders: LeaderboardEntry[]
    }
  }>({
    queryKey: ['leaderboard', period, category],
    queryFn: () => leaderboardApi.get({ period, category, limit: 20 }),
  })

  const { data: techExpertsData } = useQuery<{
    data: {
      tech_stack: string | null
      experts: TechExpert[]
    }
  }>({
    queryKey: ['tech-experts'],
    queryFn: () => leaderboardApi.getTechExperts(undefined, 10),
  })

  const { data: bestCasesData } = useQuery<{
    data: {
      crisis_type: string | null
      cases: BestCase[]
    }
  }>({
    queryKey: ['best-cases'],
    queryFn: () => leaderboardApi.getBestCases(undefined, 10),
  })

  const leaders = leaderboardData?.data.leaders || []
  const techExperts = techExpertsData?.data.experts || []
  const bestCases = bestCasesData?.data.cases || []

  return (
    <div>
      <h1 className="text-2xl font-bold mb-6">리더보드</h1>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2">
          <div className="bg-white rounded-lg shadow-sm">
            <div className="p-4 border-b">
              <div className="flex gap-4">
                <select
                  value={period}
                  onChange={(e) => setPeriod(e.target.value)}
                  className="px-3 py-2 border rounded-lg"
                >
                  <option value="all">전체</option>
                  <option value="monthly">이번 달</option>
                  <option value="weekly">이번 주</option>
                </select>
                <select
                  value={category}
                  onChange={(e) => setCategory(e.target.value)}
                  className="px-3 py-2 border rounded-lg"
                >
                  <option value="karma">포인트</option>
                  <option value="posts">게시물 수</option>
                  <option value="helpful">도움됐어요</option>
                </select>
              </div>
            </div>

            {isLoading ? (
              <div className="p-8 text-center">로딩 중...</div>
            ) : leaders.length === 0 ? (
              <div className="p-8 text-center text-gray-500">데이터가 없습니다.</div>
            ) : (
              <div className="divide-y">
                {leaders.map((leader) => (
                  <Link
                    key={leader.user_id}
                    to={`/profile/${leader.user_id}`}
                    className="flex items-center p-4 hover:bg-gray-50"
                  >
                    <div className="w-8 text-center font-bold text-gray-400">
                      {leader.rank <= 3 ? (
                        <span className={`text-lg ${
                          leader.rank === 1 ? 'text-yellow-500' :
                          leader.rank === 2 ? 'text-gray-400' :
                          'text-orange-400'
                        }`}>
                          {leader.rank === 1 ? '🥇' : leader.rank === 2 ? '🥈' : '🥉'}
                        </span>
                      ) : (
                        leader.rank
                      )}
                    </div>
                    <div className="flex-1 ml-4">
                      <div className="font-medium">{leader.username}</div>
                      <div className="text-sm text-gray-500">
                        {LEVEL_LABELS[leader.level] || leader.level}
                      </div>
                    </div>
                    <div className="text-right">
                      <div className="font-bold text-primary-600">{leader.score.toLocaleString()}</div>
                      <div className="text-xs text-gray-500">
                        {category === 'karma' ? '포인트' : category === 'posts' ? '게시물' : '도움됐어요'}
                      </div>
                    </div>
                  </Link>
                ))}
              </div>
            )}
          </div>
        </div>

        <div className="space-y-6">
          <div className="bg-white rounded-lg shadow-sm">
            <div className="p-4 border-b">
              <h2 className="font-semibold">기술 전문가</h2>
            </div>
            {techExperts.length === 0 ? (
              <div className="p-4 text-center text-gray-500">데이터가 없습니다.</div>
            ) : (
              <div className="divide-y">
                {techExperts.slice(0, 5).map((expert) => (
                  <Link
                    key={expert.user_id}
                    to={`/profile/${expert.user_id}`}
                    className="flex items-center p-3 hover:bg-gray-50"
                  >
                    <div className="w-6 text-sm text-gray-400">{expert.rank}</div>
                    <div className="flex-1 ml-2">
                      <div className="font-medium text-sm">{expert.username}</div>
                    </div>
                    <div className="text-xs text-gray-500">
                      {expert.post_count}개 · {expert.helpful_received} 도움
                    </div>
                  </Link>
                ))}
              </div>
            )}
          </div>

          <div className="bg-white rounded-lg shadow-sm">
            <div className="p-4 border-b">
              <h2 className="font-semibold">베스트 케이스</h2>
            </div>
            {bestCases.length === 0 ? (
              <div className="p-4 text-center text-gray-500">데이터가 없습니다.</div>
            ) : (
              <div className="divide-y">
                {bestCases.slice(0, 5).map((caseItem) => (
                  <Link
                    key={caseItem.post_id}
                    to={`/posts/${caseItem.post_id}`}
                    className="block p-3 hover:bg-gray-50"
                  >
                    <div className="font-medium text-sm line-clamp-1">{caseItem.title}</div>
                    <div className="text-xs text-gray-500 mt-1">
                      {caseItem.author} · {caseItem.helpful_count} 도움
                    </div>
                    {caseItem.crisis_types.length > 0 && (
                      <div className="flex gap-1 mt-1">
                        {caseItem.crisis_types.slice(0, 2).map((type) => (
                          <span key={type} className="px-1.5 py-0.5 bg-red-100 text-red-700 text-xs rounded">
                            {type.replace('_', ' ')}
                          </span>
                        ))}
                      </div>
                    )}
                  </Link>
                ))}
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  )
}
