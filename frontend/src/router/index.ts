import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      name: 'portal-home',
      component: () => import('../views/portal/PortalHome.vue')
    },
    {
      path: '/admin/login',
      name: 'admin-login',
      component: () => import('../views/admin/AdminLogin.vue')
    },
    {
      path: '/admin',
      component: () => import('../views/admin/AdminLayout.vue'),
      meta: { requiresAuth: true },
      redirect: '/admin/applications',
      children: [
        {
          path: 'applications',
          name: 'admin-applications',
          component: () => import('../views/admin/AdminPlaceholder.vue')
        },
        {
          path: 'categories',
          name: 'admin-categories',
          component: () => import('../views/admin/AdminPlaceholder.vue')
        },
        {
          path: 'tags',
          name: 'admin-tags',
          component: () => import('../views/admin/AdminPlaceholder.vue')
        },
        {
          path: 'recommendations',
          name: 'admin-recommendations',
          component: () => import('../views/admin/AdminPlaceholder.vue')
        },
        {
          path: 'settings',
          name: 'admin-settings',
          component: () => import('../views/admin/AdminPlaceholder.vue')
        }
      ]
    }
  ]
})

router.beforeEach((to) => {
  const auth = useAuthStore()
  if (to.meta.requiresAuth && !auth.isAuthenticated) {
    return { name: 'admin-login', query: { redirect: to.fullPath } }
  }
  if (to.name === 'admin-login' && auth.isAuthenticated) {
    return { name: 'admin-applications' }
  }
  return true
})

export default router
