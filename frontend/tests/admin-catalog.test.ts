import { mount, flushPromises } from '@vue/test-utils'
import { describe, expect, it, vi } from 'vitest'
import ApplicationForm from '../src/components/admin/ApplicationForm.vue'
import CategoryForm from '../src/components/admin/CategoryForm.vue'
import TagForm from '../src/components/admin/TagForm.vue'
import AdminApplications from '../src/views/admin/AdminApplications.vue'

const adminApi = vi.hoisted(() => ({
  getAdminApplications: vi.fn(),
  getAdminCategories: vi.fn(),
  saveApplication: vi.fn()
}))

vi.mock('../src/api/admin', () => ({
  getAdminApplications: adminApi.getAdminApplications,
  getAdminCategories: adminApi.getAdminCategories,
  saveApplication: adminApi.saveApplication
}))

describe('admin catalog', () => {
  it('application form requires a valid URL', async () => {
    const wrapper = mount(ApplicationForm, { props: { categories: [] } })

    await wrapper.find('input:not([type])').setValue('Report Bot')
    await wrapper.find('input[type="url"]').setValue('ftp://example.com')
    await wrapper.find('form').trigger('submit.prevent')

    expect(wrapper.text()).toContain('入口 URL 必须以 http:// 或 https:// 开头')
    expect(wrapper.emitted('save')).toBeUndefined()
  })

  it('application form emits a save payload', async () => {
    const wrapper = mount(ApplicationForm, { props: { categories: [] } })

    await wrapper.find('input:not([type])').setValue('Report Bot')
    await wrapper.find('input[type="url"]').setValue('https://ai.example.com/report')
    await wrapper.find('form').trigger('submit.prevent')

    expect(wrapper.emitted('save')?.[0][0]).toMatchObject({
      name: 'Report Bot',
      entry_url: 'https://ai.example.com/report',
      status: 'draft'
    })
  })

  it('category form requires name and code', async () => {
    const wrapper = mount(CategoryForm)

    await wrapper.find('form').trigger('submit.prevent')

    expect(wrapper.emitted('save')).toBeUndefined()
  })

  it('tag form requires name and code', async () => {
    const wrapper = mount(TagForm)

    await wrapper.find('form').trigger('submit.prevent')

    expect(wrapper.emitted('save')).toBeUndefined()
  })

  it('application list shows app status and saves through API wrapper', async () => {
    adminApi.getAdminApplications.mockResolvedValue({
      items: [
        {
          id: 'app-1',
          name: 'Report Bot',
          entry_url: 'https://ai.example.com/report',
          status: 'published',
          is_featured: false,
          sort_order: 0,
          featured_order: 0,
          tags: [],
          category: { id: 'cat-1', name: 'Writing', code: 'writing', sort_order: 1 }
        }
      ]
    })
    adminApi.getAdminCategories.mockResolvedValue([{ id: 'cat-1', name: 'Writing', code: 'writing', sort_order: 1 }])
    adminApi.saveApplication.mockResolvedValue({})

    const wrapper = mount(AdminApplications)
    await flushPromises()

    expect(wrapper.text()).toContain('Report Bot')
    expect(wrapper.text()).toContain('上架')

    await wrapper.findComponent(ApplicationForm).vm.$emit('save', {
      name: 'Data Bot',
      entry_url: 'https://ai.example.com/data',
      tag_ids: []
    })
    await flushPromises()

    expect(adminApi.saveApplication).toHaveBeenCalledWith({
      name: 'Data Bot',
      entry_url: 'https://ai.example.com/data',
      tag_ids: []
    })
  })
})
