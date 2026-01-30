import { useState } from 'react'
import { useMutation } from '@tanstack/react-query'
import { authApi, userApi } from '../services/api'
import { useAuthStore } from '../store/authStore'

export default function VerifyEmailPage() {
  const user = useAuthStore((state) => state.user)
  const setAuth = useAuthStore((state) => state.setAuth)
  const token = useAuthStore((state) => state.token)
  const [code, setCode] = useState('')
  const [message, setMessage] = useState('')
  const [error, setError] = useState('')
  const [codeSent, setCodeSent] = useState(false)

  const sendCodeMutation = useMutation({
    mutationFn: () => authApi.sendVerification(user?.email || ''),
    onSuccess: () => {
      setCodeSent(true)
      setMessage('인증 코드가 이메일로 발송되었습니다.')
      setError('')
    },
    onError: (err: unknown) => {
      const error = err as { response?: { data?: { detail?: string } } }
      setError(error.response?.data?.detail || '코드 발송에 실패했습니다.')
    },
  })

  const confirmCodeMutation = useMutation({
    mutationFn: () => authApi.confirmVerification(user?.email || '', code),
    onSuccess: async (response) => {
      setMessage(
        response.data.badge_awarded
          ? 'Verified Developer 뱃지를 획득했습니다!'
          : '이메일 인증이 완료되었습니다.'
      )
      setError('')

      if (token) {
        const userResponse = await userApi.getMe()
        setAuth(userResponse.data, token)
      }
    },
    onError: (err: unknown) => {
      const error = err as { response?: { data?: { detail?: string } } }
      setError(error.response?.data?.detail || '인증에 실패했습니다.')
    },
  })

  if (!user) {
    return (
      <div className="max-w-md mx-auto mt-16 text-center">
        <p>로그인이 필요합니다.</p>
      </div>
    )
  }

  return (
    <div className="max-w-md mx-auto mt-16">
      <h1 className="text-2xl font-bold text-center mb-8">이메일 인증</h1>

      <div className="bg-white p-6 rounded-lg shadow-sm">
        {message && (
          <div className="bg-green-50 text-green-600 p-3 rounded-lg text-sm mb-4">
            {message}
          </div>
        )}

        {error && (
          <div className="bg-red-50 text-red-600 p-3 rounded-lg text-sm mb-4">
            {error}
          </div>
        )}

        <p className="text-gray-600 mb-4">
          이메일: <strong>{user.email}</strong>
        </p>

        {!codeSent ? (
          <button
            onClick={() => sendCodeMutation.mutate()}
            disabled={sendCodeMutation.isPending}
            className="w-full bg-primary-600 text-white py-2 rounded-lg hover:bg-primary-700 disabled:opacity-50"
          >
            {sendCodeMutation.isPending ? '발송 중...' : '인증 코드 받기'}
          </button>
        ) : (
          <div className="space-y-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                인증 코드
              </label>
              <input
                type="text"
                value={code}
                onChange={(e) => setCode(e.target.value.toUpperCase())}
                className="w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
                placeholder="6자리 코드 입력"
                maxLength={6}
              />
            </div>

            <button
              onClick={() => confirmCodeMutation.mutate()}
              disabled={confirmCodeMutation.isPending || code.length < 6}
              className="w-full bg-primary-600 text-white py-2 rounded-lg hover:bg-primary-700 disabled:opacity-50"
            >
              {confirmCodeMutation.isPending ? '확인 중...' : '인증하기'}
            </button>

            <button
              onClick={() => sendCodeMutation.mutate()}
              disabled={sendCodeMutation.isPending}
              className="w-full text-primary-600 py-2 hover:underline"
            >
              코드 재발송
            </button>
          </div>
        )}

        <div className="mt-6 p-4 bg-blue-50 rounded-lg">
          <p className="text-sm text-blue-800">
            회사 이메일로 인증하면 <strong>Verified Developer</strong> 뱃지를 받을 수 있습니다.
          </p>
        </div>
      </div>
    </div>
  )
}
