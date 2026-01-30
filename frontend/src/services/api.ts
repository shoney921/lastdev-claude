import axios from 'axios'
import { useAuthStore } from '../store/authStore'

const api = axios.create({
  baseURL: '/api/v1',
  headers: {
    'Content-Type': 'application/json',
  },
})

api.interceptors.request.use((config) => {
  const token = useAuthStore.getState().token
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      useAuthStore.getState().logout()
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

export const authApi = {
  register: (data: { email: string; password: string; username: string }) =>
    api.post('/auth/register', data),
  login: (data: { email: string; password: string }) =>
    api.post('/auth/login', data),
  sendVerification: (email: string) =>
    api.post('/auth/verify-email/send', { email }),
  confirmVerification: (email: string, code: string) =>
    api.post('/auth/verify-email/confirm', { email, code }),
}

export const userApi = {
  getMe: () => api.get('/users/me'),
  getProfile: (userId: number) => api.get(`/users/${userId}/profile`),
}

export const postApi = {
  list: (params?: {
    page?: number
    page_size?: number
    tech_stack?: string
    crisis_type?: string
    company_size?: string
    search?: string
  }) => api.get('/posts/', { params }),
  get: (id: number) => api.get(`/posts/${id}`),
  create: (data: {
    title: string
    content: string
    writing_mode: string
    anonymity_level: string
    tags?: string[]
  }) => api.post('/posts/', data),
  update: (id: number, data: Partial<{
    title: string
    content: string
    anonymity_level: string
    status: string
  }>) => api.put(`/posts/${id}`, data),
  publish: (id: number) => api.post(`/posts/${id}/publish`),
  delete: (id: number) => api.delete(`/posts/${id}`),
  markHelpful: (id: number) => api.post(`/posts/${id}/helpful`),
}

export const interviewApi = {
  start: (topic?: string) => api.post('/interview/start', { topic }),
  respond: (sessionId: string, response: string) =>
    api.post('/interview/respond', null, { params: { session_id: sessionId, response } }),
  generate: (sessionId: string, title?: string, anonymityLevel?: string) =>
    api.post('/interview/generate', {
      session_id: sessionId,
      title,
      anonymity_level: anonymityLevel || 'level_1',
    }),
}

export const cardApi = {
  get: (slug: string) => api.get(`/cards/${slug}`),
  generate: (postId: number) => api.post(`/cards/${postId}/generate`),
  regenerate: (postId: number) => api.post(`/cards/${postId}/regenerate`),
  getOgData: (slug: string) => api.get(`/cards/${slug}/og-data`),
}

export const leaderboardApi = {
  get: (params?: { period?: string; category?: string; limit?: number }) =>
    api.get('/leaderboard/', { params }),
  getTechExperts: (techStack?: string, limit?: number) =>
    api.get('/leaderboard/tech-experts', { params: { tech_stack: techStack, limit } }),
  getBestCases: (crisisType?: string, limit?: number) =>
    api.get('/leaderboard/best-cases', { params: { crisis_type: crisisType, limit } }),
}

export default api
