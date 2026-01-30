export interface User {
  id: number
  email: string
  username: string
  role: string
  level: string
  karma_points: number
  is_active: boolean
  created_at: string
  badges: Badge[]
  is_verified: boolean
}

export interface Badge {
  badge_type: string
  earned_at: string
}

export interface Post {
  id: number
  title: string
  content: string
  writing_mode: string
  anonymity_level: string
  status: string
  view_count: number
  helpful_count: number
  created_at: string
  author: Author | null
  ai_analysis: AIAnalysis | null
  tags: string[]
  has_card: boolean
}

export interface Author {
  id: number
  username: string
  level: string
}

export interface AIAnalysis {
  company_size: string | null
  company_stage: string | null
  industry: string | null
  tech_stack: string[]
  architecture: string | null
  crisis_types: string[]
  root_cause: string | null
  decision_taken: string | null
  outcome: string | null
  lesson_summary: string | null
  confidence_score: number | null
}

export interface PostListResponse {
  posts: Post[]
  total: number
  page: number
  page_size: number
}

export interface InterviewMessage {
  role: 'user' | 'assistant'
  content: string
}

export interface InterviewSession {
  session_id: string
  current_stage: number
  total_stages: number
  question: string
  messages: InterviewMessage[]
  is_complete: boolean
}

export interface CardData {
  context: string
  challenge: string
  action: string
  result: string
  lesson: string
  tech_stack: string[]
  crisis_types: string[]
}

export interface Card {
  id: number
  post_id: number
  unique_slug: string
  card_data: CardData
  og_image_url: string | null
  created_at: string
}

export interface LeaderboardEntry {
  rank: number
  user_id: number
  username: string
  level: string
  score: number
}

export interface TechExpert {
  rank: number
  user_id: number
  username: string
  level: string
  post_count: number
  helpful_received: number
}

export interface BestCase {
  rank: number
  post_id: number
  title: string
  helpful_count: number
  view_count: number
  author: string
  author_level: string
  crisis_types: string[]
  lesson: string | null
}
