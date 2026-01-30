import type { CardData } from '../../types'

interface CaseStudyCardProps {
  cardData: CardData
  title?: string
}

export default function CaseStudyCard({ cardData, title }: CaseStudyCardProps) {
  return (
    <div className="bg-gradient-to-br from-gray-900 to-gray-800 text-white rounded-xl p-6 shadow-xl max-w-md">
      {title && (
        <h2 className="text-xl font-bold mb-4 border-b border-gray-700 pb-3">
          {title}
        </h2>
      )}

      <div className="space-y-4">
        <div>
          <h3 className="text-sm font-medium text-gray-400 uppercase mb-1">Context</h3>
          <p className="text-gray-200">{cardData.context}</p>
        </div>

        <div>
          <h3 className="text-sm font-medium text-red-400 uppercase mb-1">Challenge</h3>
          <p className="text-gray-200">{cardData.challenge}</p>
        </div>

        <div>
          <h3 className="text-sm font-medium text-blue-400 uppercase mb-1">Action</h3>
          <p className="text-gray-200">{cardData.action}</p>
        </div>

        <div>
          <h3 className="text-sm font-medium text-green-400 uppercase mb-1">Result</h3>
          <p className="text-gray-200">{cardData.result}</p>
        </div>

        <div className="bg-yellow-500/20 rounded-lg p-3 mt-4">
          <h3 className="text-sm font-medium text-yellow-400 uppercase mb-1">Lesson</h3>
          <p className="text-yellow-100 font-medium">{cardData.lesson}</p>
        </div>
      </div>

      {(cardData.tech_stack?.length > 0 || cardData.crisis_types?.length > 0) && (
        <div className="mt-4 pt-4 border-t border-gray-700">
          <div className="flex flex-wrap gap-2">
            {cardData.tech_stack?.map((tech) => (
              <span key={tech} className="px-2 py-1 bg-blue-500/30 text-blue-300 text-xs rounded">
                {tech}
              </span>
            ))}
            {cardData.crisis_types?.map((type) => (
              <span key={type} className="px-2 py-1 bg-red-500/30 text-red-300 text-xs rounded">
                {type.replace('_', ' ')}
              </span>
            ))}
          </div>
        </div>
      )}

      <div className="mt-4 text-center text-xs text-gray-500">
        LastDev Case Study
      </div>
    </div>
  )
}
