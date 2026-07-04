import { http } from './http'
import type { AdminMe, ApplicationDetail, ApplicationList, Category, LoginResponse, PortalSettings, Tag } from './types'

export interface LoginPayload {
  username: string
  password: string
}

export async function login(payload: LoginPayload) {
  const response = await http.post<LoginResponse>('/admin/auth/login', payload)
  return response.data
}

export async function getCurrentAdmin() {
  const response = await http.get<AdminMe>('/admin/auth/me')
  return response.data
}

export async function logout() {
  const response = await http.post<{ ok: boolean }>('/admin/auth/logout')
  return response.data
}

export async function getAdminApplications() {
  const response = await http.get<ApplicationList>('/admin/applications')
  return response.data
}

export async function saveApplication(payload: Record<string, unknown>, id?: string) {
  const response = id
    ? await http.put<ApplicationDetail>(`/admin/applications/${id}`, payload)
    : await http.post<ApplicationDetail>('/admin/applications', payload)
  return response.data
}

export async function patchApplicationStatus(id: string, status: string) {
  const response = await http.patch<ApplicationDetail>(`/admin/applications/${id}/status`, { status })
  return response.data
}

export async function patchApplicationFeatured(id: string, isFeatured: boolean, featuredOrder = 0) {
  const response = await http.patch<ApplicationDetail>(`/admin/applications/${id}/featured`, {
    is_featured: isFeatured,
    featured_order: featuredOrder
  })
  return response.data
}
export async function getAdminCategories() {
  const response = await http.get<Category[]>('/admin/categories')
  return response.data
}

export async function saveCategory(payload: Record<string, unknown>, id?: string) {
  const response = id ? await http.put<Category>(`/admin/categories/${id}`, payload) : await http.post<Category>('/admin/categories', payload)
  return response.data
}

export async function getAdminTags() {
  const response = await http.get<Tag[]>('/admin/tags')
  return response.data
}

export async function saveTag(payload: Record<string, unknown>, id?: string) {
  const response = id ? await http.put<Tag>(`/admin/tags/${id}`, payload) : await http.post<Tag>('/admin/tags', payload)
  return response.data
}

export async function getAdminSettings() {
  const response = await http.get<PortalSettings>('/admin/settings')
  return response.data
}

export async function savePortalSettings(payload: PortalSettings) {
  const response = await http.put<PortalSettings>('/admin/settings', payload)
  return response.data
}

export async function uploadBranding(file: File) {
  const formData = new FormData()
  formData.append('file', file)
  const response = await http.post<{ url: string }>('/admin/uploads/branding', formData, {
    headers: { 'Content-Type': 'multipart/form-data' }
  })
  return response.data
}
