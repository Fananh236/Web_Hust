import { fileURLToPath, URL } from 'node:url'

import tailwindcss from '@tailwindcss/vite'
import vue from '@vitejs/plugin-vue'
import { loadEnv } from 'vite'
import { defineConfig } from 'vitest/config'

export default defineConfig(({ mode }) => {
  // Báo lỗi ngay ở terminal thay vì để frontend gọi API sai địa chỉ. Test tự đặt giá trị bên dưới.
  if (mode !== 'test' && !loadEnv(mode, import.meta.dirname).VITE_API_BASE_URL) {
    throw new Error('Thiếu VITE_API_BASE_URL. Hãy sao chép .env.example thành .env.')
  }

  return {
    plugins: [vue(), tailwindcss()],
    resolve: {
      alias: { '@': fileURLToPath(new URL('./src', import.meta.url)) },
    },
    server: {
      port: 5173,
      // CORS của backend chỉ cho phép cổng 5173, nên không tự chuyển sang cổng khác.
      strictPort: true,
    },
    test: {
      environment: 'happy-dom',
      include: ['tests/**/*.test.ts'],
      env: { VITE_API_BASE_URL: 'http://api.test/api/v1' },
    },
  }
})
