import { http } from './http'
import type { ApplicationDetail, ApplicationList, Category, PortalSettings, Tag } from './types'

export interface ApplicationQuery {
  keyword?: string
  category_id?: string
  featured?: boolean
}

export async function getPortalSettings() {
  const response = await http.get<PortalSettings>('/public/settings')
  return response.data
}

export async function getCategories() {
  const response = await http.get<Category[]>('/public/categories')
  return response.data
}

export async function getTags() {
  const response = await http.get<Tag[]>('/public/tags')
  return response.data
}

export async function getApplications(params: ApplicationQuery = {}) {
  const response = await http.get<ApplicationList>('/public/applications', { params })
  return response.data
}

export async function getApplication(id: string) {
  const response = await http.get<ApplicationDetail>(`/public/applications/${id}`)
  return response.data
}
