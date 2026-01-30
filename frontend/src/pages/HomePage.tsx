import { Link } from 'react-router-dom'

export default function HomePage() {
  return (
    <div className="text-center py-16">
      <h1 className="text-4xl font-bold text-gray-900 mb-4">
        멸종위기 개발 플랫폼
      </h1>
      <p className="text-xl text-gray-600 mb-8 max-w-2xl mx-auto">
        실패 직전의 개발 경험을 공유하고 배우세요.
        AI가 당신의 경험을 구조화하여 다른 개발자들에게 귀중한 교훈을 전달합니다.
      </p>
      <div className="flex justify-center gap-4">
        <Link
          to="/posts/create"
          className="bg-primary-600 text-white px-6 py-3 rounded-lg text-lg hover:bg-primary-700"
        >
          경험 공유하기
        </Link>
        <Link
          to="/posts"
          className="bg-white text-primary-600 border border-primary-600 px-6 py-3 rounded-lg text-lg hover:bg-primary-50"
        >
          사례 탐색하기
        </Link>
      </div>

      <div className="mt-16 grid grid-cols-1 md:grid-cols-3 gap-8 max-w-4xl mx-auto">
        <div className="p-6 bg-white rounded-lg shadow-sm">
          <h3 className="font-semibold text-lg mb-2">AI 인터뷰</h3>
          <p className="text-gray-600">
            AI가 질문을 통해 당신의 경험을 체계적으로 정리해드립니다.
          </p>
        </div>
        <div className="p-6 bg-white rounded-lg shadow-sm">
          <h3 className="font-semibold text-lg mb-2">익명 보장</h3>
          <p className="text-gray-600">
            3단계 익명성으로 민감한 정보를 안전하게 공유하세요.
          </p>
        </div>
        <div className="p-6 bg-white rounded-lg shadow-sm">
          <h3 className="font-semibold text-lg mb-2">Case Study 카드</h3>
          <p className="text-gray-600">
            경험이 자동으로 구조화된 카드로 변환됩니다.
          </p>
        </div>
      </div>
    </div>
  )
}
