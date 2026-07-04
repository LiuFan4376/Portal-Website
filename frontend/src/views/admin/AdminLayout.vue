<template>
  <main class="admin-shell">
    <aside class="sidebar">
      <h1>AI Portal Admin</h1>
      <RouterLink to="/admin/applications">应用管理</RouterLink>
      <RouterLink to="/admin/categories">分类管理</RouterLink>
      <RouterLink to="/admin/tags">标签管理</RouterLink>
      <RouterLink to="/admin/recommendations">推荐配置</RouterLink>
      <RouterLink to="/admin/settings">门户设置</RouterLink>
    </aside>
    <section class="admin-main">
      <header>
        <span>{{ auth.username || '管理员' }}</span>
        <button type="button" @click="handleLogout">退出</button>
      </header>
      <RouterView />
    </section>
  </main>
</template>

<script setup lang="ts">
import { onMounted } from 'vue'
import { RouterLink, RouterView, useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const auth = useAuthStore()
const router = useRouter()

onMounted(() => {
  if (auth.isAuthenticated) {
    void auth.loadMe().catch(() => auth.logout())
  }
})

async function handleLogout() {
  auth.logout()
  await router.push('/admin/login')
}
</script>

<style scoped>
.admin-shell {
  display: grid;
  grid-template-columns: 220px 1fr;
  min-width: 1180px;
  min-height: 100vh;
  background: #f6f7f9;
}

.sidebar {
  display: grid;
  align-content: start;
  gap: 8px;
  border-right: 1px solid #e5e7eb;
  padding: 20px;
  background: #111827;
}

.sidebar h1 {
  margin: 0 0 18px;
  color: #ffffff;
  font-size: 18px;
}

.sidebar a {
  border-radius: 8px;
  padding: 10px 12px;
  color: #d1d5db;
  text-decoration: none;
}

.sidebar a.router-link-active {
  background: #ffffff;
  color: #111827;
}

.admin-main {
  min-width: 0;
}

header {
  display: flex;
  align-items: center;
  justify-content: flex-end;
  gap: 12px;
  height: 64px;
  border-bottom: 1px solid #e5e7eb;
  padding: 0 24px;
  background: #ffffff;
}

button {
  height: 34px;
  border: 1px solid #d1d5db;
  border-radius: 8px;
  padding: 0 12px;
  background: #ffffff;
  cursor: pointer;
}
</style>
