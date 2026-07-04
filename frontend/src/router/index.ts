import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      name: 'portal-home',
      component: () => import('../views/portal/PortalHome.vue')
    }
  ]
})

export default router
