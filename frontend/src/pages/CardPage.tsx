import { useParams } from 'react-router-dom'
import { useQuery } from '@tanstack/react-query'
import { cardApi, postApi } from '../services/api'
import CaseStudyCard from '../components/card/CaseStudyCard'
import type { Card, Post } from '../types'

export default function CardPage() {
  const { slug } = useParams<{ slug: string }>()

  const { data: cardData, isLoading: cardLoading } = useQuery<{ data: Card }>({
    queryKey: ['card', slug],
    queryFn: () => cardApi.get(slug!),
    enabled: !!slug,
  })

  const postId = cardData?.data.post_id

  const { data: postData } = useQuery<{ data: Post }>({
    queryKey: ['post', postId],
    queryFn: () => postApi.get(postId!),
    enabled: !!postId,
  })

  if (cardLoading) {
    return <div className="text-center py-8">로딩 중...</div>
  }

  const card = cardData?.data
  const post = postData?.data

  if (!card) {
    return <div className="text-center py-8">카드를 찾을 수 없습니다.</div>
  }

  const shareUrl = `${window.location.origin}/cards/${slug}`

  const handleShare = async () => {
    if (navigator.share) {
      try {
        await navigator.share({
          title: post?.title || 'Case Study',
          text: card.card_data.lesson,
          url: shareUrl,
        })
      } catch {
        // User cancelled or error occurred
      }
    } else {
      navigator.clipboard.writeText(shareUrl)
      alert('링크가 복사되었습니다.')
    }
  }

  const handleTwitterShare = () => {
    const text = `${card.card_data.lesson}\n\n#개발자 #위기극복 #CaseStudy`
    window.open(
      `https://twitter.com/intent/tweet?text=${encodeURIComponent(text)}&url=${encodeURIComponent(shareUrl)}`,
      '_blank'
    )
  }

  const handleLinkedInShare = () => {
    window.open(
      `https://www.linkedin.com/sharing/share-offsite/?url=${encodeURIComponent(shareUrl)}`,
      '_blank'
    )
  }

  return (
    <div className="max-w-2xl mx-auto">
      <div className="flex justify-center mb-8">
        <CaseStudyCard cardData={card.card_data} title={post?.title} />
      </div>

      <div className="bg-white p-6 rounded-lg shadow-sm">
        <h2 className="font-semibold mb-4">공유하기</h2>
        <div className="flex gap-4">
          <button
            onClick={handleShare}
            className="flex-1 px-4 py-2 border rounded-lg hover:bg-gray-50"
          >
            링크 복사
          </button>
          <button
            onClick={handleTwitterShare}
            className="flex-1 px-4 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600"
          >
            Twitter
          </button>
          <button
            onClick={handleLinkedInShare}
            className="flex-1 px-4 py-2 bg-blue-700 text-white rounded-lg hover:bg-blue-800"
          >
            LinkedIn
          </button>
        </div>

        {post && (
          <div className="mt-6 pt-6 border-t">
            <a
              href={`/posts/${post.id}`}
              className="text-primary-600 hover:underline"
            >
              원본 글 보기
            </a>
          </div>
        )}
      </div>
    </div>
  )
}
