import { defineStore } from 'pinia'
import * as adminApi from '@/api/admin'

const TOKEN_KEY = 'ai-portal:admin-token'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    token: localStorage.getItem(TOKEN_KEY) || '',
    username: ''
  }),
  getters: {
    isAuthenticated: (state) => Boolean(state.token)
  },
  actions: {
    async login(username: string, password: string) {
      const response = await adminApi.login({ username, password })
      this.token = response.access_token
      localStorage.setItem(TOKEN_KEY, response.access_token)
    },
    async loadMe() {
      const me = await adminApi.getCurrentAdmin()
      this.username = me.username
      return me
    },
    logout() {
      this.token = ''
      this.username = ''
      localStorage.removeItem(TOKEN_KEY)
    }
  }
})
