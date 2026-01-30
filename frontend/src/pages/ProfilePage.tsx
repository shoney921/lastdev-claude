import { useParams, Link } from 'react-router-dom'
import { useQuery } from '@tanstack/react-query'
import { userApi, postApi } from '../services/api'
import { useAuthStore } from '../store/authStore'
import type { PostListResponse } from '../types'

const BADGE_LABELS: Record<string, string> = {
  verified_developer: 'Verified Developer',
  first_post: 'First Post',
  helpful_10: '10 Helpful',
  helpful_50: '50 Helpful',
  helpful_100: '100 Helpful',
  crisis_survivor: 'Crisis Survivor',
  top_contributor: 'Top Contributor',
}

const LEVEL_LABELS: Record<string, string> = {
  newcomer: 'Newcomer',
  survivor: 'Survivor',
  veteran: 'Veteran',
  crisis_master: 'Crisis Master',
  legend: 'Legend',
}

interface ProfileData {
  id: number
  username: string
  level: string
  karma_points: number
  badges: { badge_type: string; earned_at: string }[]
  is_verified: boolean
  post_count: number
  helpful_received: number
  created_at: string
}

export default function ProfilePage() {
  const { userId } = useParams<{ userId: string }>()
  const currentUser = useAuthStore((state) => state.user)
  const isOwnProfile = currentUser?.id === Number(userId)

  const { data: profileData, isLoading: profileLoading } = useQuery<{ data: ProfileData }>({
    queryKey: ['profile', userId],
    queryFn: () => userApi.getProfile(Number(userId)),
    enabled: !!userId,
  })

  const { data: postsData } = useQuery<{ data: PostListResponse }>({
    queryKey: ['user-posts', userId],
    queryFn: () => postApi.list({ page: 1, page_size: 10 }),
    enabled: !!userId,
  })

  if (profileLoading) {
    return <div className="text-center py-8">로딩 중...</div>
  }

  const profile = profileData?.data
  if (!profile) {
    return <div className="text-center py-8">프로필을 찾을 수 없습니다.</div>
  }

  return (
    <div className="max-w-3xl mx-auto">
      <div className="bg-white rounded-lg shadow-sm p-6 mb-6">
        <div className="flex items-start justify-between">
          <div>
            <div className="flex items-center gap-3">
              <h1 className="text-2xl font-bold">{profile.username}</h1>
              {profile.is_verified && (
                <span className="px-2 py-1 bg-blue-100 text-blue-700 text-xs rounded font-medium">
                  Verified
                </span>
              )}
            </div>
            <div className="flex items-center gap-4 mt-2 text-gray-600">
              <span className="px-3 py-1 bg-gray-100 rounded-full text-sm font-medium">
                {LEVEL_LABELS[profile.level] || profile.level}
              </span>
              <span>{profile.karma_points} 포인트</span>
            </div>
          </div>
          {isOwnProfile && (
            <Link
              to="/verify-email"
              className="text-primary-600 hover:underline text-sm"
            >
              이메일 인증
            </Link>
          )}
        </div>

        <div className="grid grid-cols-3 gap-4 mt-6 text-center">
          <div className="p-4 bg-gray-50 rounded-lg">
            <div className="text-2xl font-bold text-primary-600">{profile.post_count}</div>
            <div className="text-sm text-gray-500">게시물</div>
          </div>
          <div className="p-4 bg-gray-50 rounded-lg">
            <div className="text-2xl font-bold text-green-600">{profile.helpful_received}</div>
            <div className="text-sm text-gray-500">도움됐어요</div>
          </div>
          <div className="p-4 bg-gray-50 rounded-lg">
            <div className="text-2xl font-bold text-yellow-600">{profile.badges.length}</div>
            <div className="text-sm text-gray-500">뱃지</div>
          </div>
        </div>

        {profile.badges.length > 0 && (
          <div className="mt-6">
            <h3 className="font-semibold mb-3">뱃지</h3>
            <div className="flex flex-wrap gap-2">
              {profile.badges.map((badge, idx) => (
                <span
                  key={idx}
                  className="px-3 py-2 bg-gradient-to-r from-yellow-100 to-yellow-200 text-yellow-800 rounded-lg text-sm font-medium"
                  title={new Date(badge.earned_at).toLocaleDateString('ko-KR')}
                >
                  {BADGE_LABELS[badge.badge_type] || badge.badge_type}
                </span>
              ))}
            </div>
          </div>
        )}

        <div className="mt-4 text-sm text-gray-500">
          가입일: {new Date(profile.created_at).toLocaleDateString('ko-KR')}
        </div>
      </div>

      {postsData?.data.posts && postsData.data.posts.length > 0 && (
        <div className="bg-white rounded-lg shadow-sm p-6">
          <h2 className="font-semibold mb-4">최근 게시물</h2>
          <div className="space-y-3">
            {postsData.data.posts.slice(0, 5).map((post) => (
              <Link
                key={post.id}
                to={`/posts/${post.id}`}
                className="block p-4 border rounded-lg hover:bg-gray-50"
              >
                <div className="font-medium">{post.title}</div>
                <div className="text-sm text-gray-500 mt-1">
                  {new Date(post.created_at).toLocaleDateString('ko-KR')} · 도움 {post.helpful_count}
                </div>
              </Link>
            ))}
          </div>
        </div>
      )}
    </div>
  )
}
