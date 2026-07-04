export interface Category {
  id: string
  name: string
  code: string
  sort_order: number
}

export interface Tag {
  id: string
  name: string
  code: string
  color?: string | null
}

export interface ApplicationSummary {
  id: string
  name: string
  description?: string | null
  entry_url: string
  icon_url?: string | null
  category?: Category | null
  tags: Tag[]
  scenario?: string | null
  status: string
  sort_order: number
  is_featured: boolean
  featured_order: number
}

export interface ApplicationDetail extends ApplicationSummary {
  usage_guide?: string | null
}

export interface ApplicationList {
  items: ApplicationSummary[]
}

export interface PortalSettings {
  portal_name: string
  logo_url?: string | null
  background_type: string
  background_image_url?: string | null
  background_color?: string | null
}

export interface LoginResponse {
  access_token: string
  token_type: string
}

export interface AdminMe {
  id: string
  username: string
}
