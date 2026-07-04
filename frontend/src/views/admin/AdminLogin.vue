<template>
  <main class="login-page">
    <form class="login-panel" @submit.prevent="submit">
      <h1>管理员登录</h1>
      <label>
        <span>账号</span>
        <input v-model="username" autocomplete="username" required>
      </label>
      <label>
        <span>密码</span>
        <input v-model="password" type="password" autocomplete="current-password" required>
      </label>
      <p v-if="error" class="error">{{ error }}</p>
      <button type="submit" :disabled="loading">{{ loading ? '登录中...' : '登录' }}</button>
    </form>
  </main>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const auth = useAuthStore()
const route = useRoute()
const router = useRouter()

const username = ref('')
const password = ref('')
const loading = ref(false)
const error = ref('')

async function submit() {
  loading.value = true
  error.value = ''
  try {
    await auth.login(username.value, password.value)
    const redirect = typeof route.query.redirect === 'string' ? route.query.redirect : '/admin/applications'
    await router.push(redirect)
  } catch {
    error.value = '账号或密码错误'
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.login-page {
  min-height: 100vh;
  display: grid;
  place-items: center;
  background: #f6f7f9;
}

.login-panel {
  display: grid;
  gap: 18px;
  width: 360px;
  border: 1px solid #e5e7eb;
  border-radius: 8px;
  padding: 28px;
  background: #ffffff;
}

h1 {
  margin: 0;
  font-size: 22px;
}

label {
  display: grid;
  gap: 6px;
  color: #4b5563;
  font-size: 13px;
}

input,
button {
  height: 40px;
  border-radius: 8px;
}

input {
  border: 1px solid #d1d5db;
  padding: 0 12px;
}

button {
  border: 0;
  background: #111827;
  color: #ffffff;
  cursor: pointer;
}

button:disabled {
  cursor: wait;
  opacity: 0.7;
}

.error {
  margin: 0;
  color: #b91c1c;
  font-size: 13px;
}
</style>
