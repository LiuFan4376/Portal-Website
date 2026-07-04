import { mount, flushPromises } from '@vue/test-utils'
import { createPinia, setActivePinia } from 'pinia'
import { beforeEach, describe, expect, it, vi } from 'vitest'
import { createMemoryHistory, createRouter } from 'vue-router'
import AdminLayout from '../src/views/admin/AdminLayout.vue'
import AdminLogin from '../src/views/admin/AdminLogin.vue'
import AdminPlaceholder from '../src/views/admin/AdminPlaceholder.vue'
import { useAuthStore } from '../src/stores/auth'

const adminApi = vi.hoisted(() => ({
  login: vi.fn(),
  getCurrentAdmin: vi.fn()
}))

vi.mock('../src/api/admin', () => ({
  login: adminApi.login,
  getCurrentAdmin: adminApi.getCurrentAdmin
}))

function makeRouter() {
  const router = createRouter({
    history: createMemoryHistory(),
    routes: [
      { path: '/admin/login', name: 'admin-login', component: AdminLogin },
      {
        path: '/admin',
        component: AdminLayout,
        meta: { requiresAuth: true },
        redirect: '/admin/applications',
        children: [
          { path: 'applications', name: 'admin-applications', component: AdminPlaceholder },
          { path: 'categories', name: 'admin-categories', component: AdminPlaceholder },
          { path: 'tags', name: 'admin-tags', component: AdminPlaceholder },
          { path: 'recommendations', name: 'admin-recommendations', component: AdminPlaceholder },
          { path: 'settings', name: 'admin-settings', component: AdminPlaceholder }
        ]
      }
    ]
  })

  router.beforeEach((to) => {
    const auth = useAuthStore()
    if (to.meta.requiresAuth && !auth.isAuthenticated) {
      return { name: 'admin-login', query: { redirect: to.fullPath } }
    }
    return true
  })

  return router
}

describe('admin auth flow', () => {
  beforeEach(() => {
    localStorage.clear()
    setActivePinia(createPinia())
    adminApi.login.mockResolvedValue({ access_token: 'token-1', token_type: 'bearer' })
    adminApi.getCurrentAdmin.mockResolvedValue({ id: 'admin-1', username: 'admin' })
  })

  it('redirects unauthenticated admin routes to login', async () => {
    const router = makeRouter()

    await router.push('/admin/applications')
    await router.isReady()

    expect(router.currentRoute.value.name).toBe('admin-login')
    expect(router.currentRoute.value.query.redirect).toBe('/admin/applications')
  })

  it('login form stores token and routes to applications', async () => {
    const pinia = createPinia()
    setActivePinia(pinia)
    const router = makeRouter()
    await router.push('/admin/login?redirect=/admin/applications')
    await router.isReady()

    const wrapper = mount(AdminLogin, { global: { plugins: [pinia, router] } })
    await wrapper.find('input[autocomplete="username"]').setValue('admin')
    await wrapper.find('input[autocomplete="current-password"]').setValue('secret')
    await wrapper.find('form').trigger('submit.prevent')
    await flushPromises()

    expect(localStorage.getItem('ai-portal:admin-token')).toBe('token-1')
    expect(router.currentRoute.value.name).toBe('admin-applications')
  })

  it('logout clears token and routes to login', async () => {
    const pinia = createPinia()
    setActivePinia(pinia)
    const auth = useAuthStore()
    auth.token = 'token-1'
    localStorage.setItem('ai-portal:admin-token', 'token-1')
    const router = makeRouter()
    await router.push('/admin/applications')
    await router.isReady()

    const wrapper = mount(AdminLayout, { global: { plugins: [pinia, router] } })
    await wrapper.find('button').trigger('click')
    await flushPromises()

    expect(localStorage.getItem('ai-portal:admin-token')).toBeNull()
    expect(router.currentRoute.value.name).toBe('admin-login')
  })
})
