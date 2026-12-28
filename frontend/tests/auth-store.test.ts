import { createPinia, setActivePinia } from 'pinia'
import { beforeEach, describe, expect, it } from 'vitest'

import { useAuthStore } from '@/stores/auth'

describe('auth store', () => {
  beforeEach(() => setActivePinia(createPinia()))

  it('tracks whether a user is present', () => {
    const auth = useAuthStore()
    expect(auth.isAuthenticated).toBe(false)

    auth.setUser({ id: 1, email: 'buyer@example.com', role: 'BUYER' })
    expect(auth.isAuthenticated).toBe(true)

    auth.clearUser()
    expect(auth.user).toBeNull()
    expect(auth.isAuthenticated).toBe(false)
  })
})
