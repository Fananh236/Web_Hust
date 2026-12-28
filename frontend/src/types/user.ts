/** Kiểu tạm thời, cần đối chiếu lại khi API contract (#6) được chốt. */
export type UserRole = 'BUYER' | 'SELLER' | 'ADMIN'

export interface User {
  id: number
  email: string
  role: UserRole
}
