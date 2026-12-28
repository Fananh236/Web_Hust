import { defineStore } from 'pinia'
import { computed, ref } from 'vue'

import type { User } from '@/types/user'

/** Chỉ giữ thông tin để hiển thị. Backend mới là nơi quyết định quyền truy cập. */
export const useAuthStore = defineStore('auth', () => {
  const user = ref<User | null>(null)
  const isAuthenticated = computed(() => user.value !== null)

  function setUser(value: User) {
    user.value = value
  }

  function clearUser() {
    user.value = null
  }

  return { user, isAuthenticated, setUser, clearUser }
})
