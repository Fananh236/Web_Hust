import { flushPromises, mount } from '@vue/test-utils'
import { createPinia } from 'pinia'
import { describe, expect, it } from 'vitest'

import App from '@/App.vue'
import router from '@/router'

async function visit(path: string) {
  await router.push(path)
  const wrapper = mount(App, { global: { plugins: [createPinia(), router] } })
  await flushPromises()
  return wrapper
}

describe('router', () => {
  it.each([
    ['/', 'Trang chủ', 'Điều hướng chính'],
    ['/login', 'Đăng nhập', 'Điều hướng chính'],
    ['/register', 'Đăng ký', 'Điều hướng chính'],
    ['/cart', 'Giỏ hàng', 'Điều hướng chính'],
    ['/seller', 'Tổng quan gian hàng', 'Điều hướng người bán'],
    ['/admin', 'Tổng quan hệ thống', 'Điều hướng quản trị'],
    ['/khong/ton-tai', 'Không tìm thấy trang', 'Điều hướng chính'],
    ['/seller/khong-ton-tai', 'Không tìm thấy trang', 'Điều hướng chính'],
  ])('renders %s inside its layout', async (path, heading, navLabel) => {
    const wrapper = await visit(path)
    expect(wrapper.get('h1').text()).toBe(heading)
    expect(wrapper.get('nav').attributes('aria-label')).toBe(navLabel)
  })

  it('navigates with links and updates the document title', async () => {
    const wrapper = await visit('/')
    expect(document.title).toBe('Shopee Clone')
    await wrapper.get('a[href="/cart"]').trigger('click')
    await flushPromises()
    await expect.poll(() => document.title).toBe('Giỏ hàng | Shopee Clone')
    expect(wrapper.get('h1').text()).toBe('Giỏ hàng')
  })
})
