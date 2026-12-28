import axios from 'axios'

import type { ApiErrorBody } from '@/types/api'

/** Lỗi thống nhất cho mọi request, để component không phải xử lý trực tiếp lỗi của Axios. */
export class ApiError extends Error {
  readonly code: string
  /** Không có giá trị khi request chưa nhận được phản hồi. */
  readonly status?: number

  constructor(code: string, message: string, status?: number) {
    super(message)
    this.name = 'ApiError'
    this.code = code
    this.status = status
  }
}

function isApiErrorBody(data: unknown): data is ApiErrorBody {
  const error = (data as Partial<ApiErrorBody> | null | undefined)?.error
  return typeof error?.code === 'string' && typeof error.message === 'string'
}

export function toApiError(error: unknown): unknown {
  // Request bị hủy chủ động không phải là lỗi cần hiển thị.
  if (!axios.isAxiosError(error) || axios.isCancel(error)) return error

  if (error.response) {
    const { data, status } = error.response
    return isApiErrorBody(data)
      ? new ApiError(data.error.code, data.error.message, status)
      : new ApiError('HTTP_ERROR', 'Request failed', status)
  }
  if (error.code === 'ECONNABORTED' || error.code === 'ETIMEDOUT') {
    return new ApiError('TIMEOUT', 'Request timed out')
  }
  return new ApiError('NETWORK_ERROR', 'Cannot reach the server')
}

export const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL,
  timeout: 10_000,
})

api.interceptors.response.use(undefined, (error: unknown) => Promise.reject(toApiError(error)))
