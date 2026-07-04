import { mount, flushPromises } from '@vue/test-utils'
import { describe, expect, it, vi, beforeEach } from 'vitest'
import AdminRecommendations from '../src/views/admin/AdminRecommendations.vue'
import AdminSettings from '../src/views/admin/AdminSettings.vue'

const adminApi = vi.hoisted(() => ({
  getAdminSettings: vi.fn(),
  savePortalSettings: vi.fn(),
  uploadBranding: vi.fn(),
  getAdminApplications: vi.fn(),
  patchApplicationFeatured: vi.fn()
}))

vi.mock('../src/api/admin', () => ({
  getAdminSettings: adminApi.getAdminSettings,
  savePortalSettings: adminApi.savePortalSettings,
  uploadBranding: adminApi.uploadBranding,
  getAdminApplications: adminApi.getAdminApplications,
  patchApplicationFeatured: adminApi.patchApplicationFeatured
}))

describe('admin settings and recommendations', () => {
  beforeEach(() => {
    adminApi.getAdminSettings.mockResolvedValue({
      portal_name: 'AI Portal',
      logo_url: null,
      background_type: 'color',
      background_color: '#f6f7f9',
      background_image_url: null
    })
    adminApi.savePortalSettings.mockResolvedValue({})
    adminApi.uploadBranding.mockResolvedValue({ url: '/uploads/branding/logo.png' })
    adminApi.getAdminApplications.mockResolvedValue({
      items: [
        {
          id: 'app-1',
          name: 'Report Bot',
          entry_url: 'https://ai.example.com/report',
          status: 'published',
          is_featured: false,
          sort_order: 0,
          featured_order: 3,
          tags: []
        }
      ]
    })
    adminApi.patchApplicationFeatured.mockResolvedValue({})
  })

  it('requires a portal name before saving', async () => {
    const wrapper = mount(AdminSettings)
    await flushPromises()

    await wrapper.find('input[required]').setValue('')
    await wrapper.find('form').trigger('submit.prevent')

    expect(adminApi.savePortalSettings).not.toHaveBeenCalled()
  })

  it('shows background upload when image background is selected', async () => {
    const wrapper = mount(AdminSettings)
    await flushPromises()

    await wrapper.find('select').setValue('image')

    expect(wrapper.text()).toContain('上传背景图')
  })

  it('writes uploaded branding URL into the settings form', async () => {
    const wrapper = mount(AdminSettings)
    await flushPromises()
    const file = new File(['fake'], 'logo.png', { type: 'image/png' })
    const input = wrapper.find('input[type="file"]')

    Object.defineProperty(input.element, 'files', { value: [file] })
    await input.trigger('change')
    await flushPromises()

    expect(wrapper.find('img').attributes('src')).toBe('/uploads/branding/logo.png')
  })

  it('recommendation order changes call featured update API', async () => {
    const wrapper = mount(AdminRecommendations)
    await flushPromises()

    await wrapper.find('input[type="number"]').setValue('1')
    await wrapper.find('button').trigger('click')
    await flushPromises()

    expect(adminApi.patchApplicationFeatured).toHaveBeenCalledWith('app-1', true, 1)
  })
})
