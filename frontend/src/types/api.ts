/** Định dạng lỗi chung của backend, xem backend/app/core/exceptions.py. */
export interface ApiErrorBody {
  error: {
    code: string
    message: string
  }
}
