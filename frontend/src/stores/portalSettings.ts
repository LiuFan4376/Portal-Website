import { defineStore } from 'pinia'
import { getPortalSettings } from '@/api/public'
import type { PortalSettings } from '@/api/types'

const fallbackSettings: PortalSettings = {
  portal_name: 'AI Portal',
  background_type: 'color',
  background_color: '#f6f7f9'
}

export const usePortalSettingsStore = defineStore('portalSettings', {
  state: () => ({
    settings: fallbackSettings,
    loading: false,
    error: ''
  }),
  actions: {
    async load() {
      this.loading = true
      this.error = ''
      try {
        this.settings = await getPortalSettings()
      } catch {
        this.settings = fallbackSettings
        this.error = '门户配置加载失败'
      } finally {
        this.loading = false
      }
    }
  }
})
