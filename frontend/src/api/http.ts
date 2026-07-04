import axios from 'axios'

export const http = axios.create({
  baseURL: '/api',
  headers: {
    'Content-Type': 'application/json'
  }
})

http.interceptors.request.use((config) => {
  const token = localStorage.getItem('ai-portal:admin-token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})
