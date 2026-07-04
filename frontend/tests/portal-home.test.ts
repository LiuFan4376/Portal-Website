import { mount, flushPromises } from '@vue/test-utils'
import { createPinia, setActivePinia } from 'pinia'
import { beforeEach, describe, expect, it, vi } from 'vitest'
import PortalHome from '../src/views/portal/PortalHome.vue'
import type { ApplicationDetail, ApplicationList, Category, PortalSettings } from '../src/api/types'

const apiState = vi.hoisted(() => ({
  appSummary: {
    id: 'app-1',
    name: 'Report Bot',
    description: 'Generate reports',
    entry_url: 'https://ai.example.com/report',
    category: { id: 'cat-1', name: 'Writing', code: 'writing', sort_order: 1 },
    tags: [{ id: 'tag-1', name: 'Report', code: 'report', color: '#2563eb' }],
    scenario: 'weekly report',
    status: 'published',
    sort_order: 0,
    is_featured: true,
    featured_order: 1
  },
  settings: {
    portal_name: 'Internal AI Hub',
    background_type: 'color',
    background_color: '#f8fafc'
  } as PortalSettings,
  applications: { items: [] } as ApplicationList,
  categories: [{ id: 'cat-1', name: 'Writing', code: 'writing', sort_order: 1 }] as Category[],
  detail: null as ApplicationDetail | null,
  getApplications: vi.fn(),
  getCategories: vi.fn(),
  getPortalSettings: vi.fn(),
  getApplication: vi.fn()
}))

vi.mock('../src/api/public', () => ({
  getApplications: apiState.getApplications,
  getCategories: apiState.getCategories,
  getPortalSettings: apiState.getPortalSettings,
  getApplication: apiState.getApplication
}))

describe('PortalHome', () => {
  beforeEach(() => {
    localStorage.clear()
    setActivePinia(createPinia())
    apiState.applications = { items: [apiState.appSummary] }
    apiState.categories = [{ id: 'cat-1', name: 'Writing', code: 'writing', sort_order: 1 }]
    apiState.detail = { ...apiState.appSummary, usage_guide: 'Paste your notes.' }
    apiState.getApplications.mockImplementation(() => Promise.resolve(apiState.applications))
    apiState.getCategories.mockImplementation(() => Promise.resolve(apiState.categories))
    apiState.getPortalSettings.mockImplementation(() => Promise.resolve(apiState.settings))
    apiState.getApplication.mockImplementation(() => Promise.resolve(apiState.detail))
  })

  it('loads applications and sends keyword updates', async () => {
    const wrapper = mount(PortalHome)
    await flushPromises()

    await wrapper.find('input[type="search"]').setValue('weekly')
    await flushPromises()

    expect(apiState.getApplications).toHaveBeenLastCalledWith({ keyword: 'weekly' })
  })

  it('opens the detail drawer when a card is clicked', async () => {
    const wrapper = mount(PortalHome)
    await flushPromises()

    await wrapper.find('.app-card').trigger('click')
    await flushPromises()

    expect(wrapper.text()).toContain('Paste your notes.')
    expect(wrapper.find('.open-link').attributes('href')).toBe('https://ai.example.com/report')
  })

  it('toggles favorites from a card', async () => {
    const wrapper = mount(PortalHome)
    await flushPromises()

    await wrapper.find('.favorite').trigger('click')

    expect(JSON.parse(localStorage.getItem('ai-portal:favorites') || '[]')).toEqual(['app-1'])
  })

  it('shows an empty state when no apps are returned', async () => {
    apiState.applications = { items: [] }
    const wrapper = mount(PortalHome)
    await flushPromises()

    expect(wrapper.text()).toContain('没有找到应用')
  })
})
