import { expect, test } from '@playwright/test'

test('admin config appears in desktop portal', async ({ page }) => {
  await page.goto('/admin/login')

  await page.getByLabel('账号').fill(process.env.E2E_ADMIN_USERNAME || 'admin')
  await page.getByLabel('密码').fill(process.env.E2E_ADMIN_PASSWORD || 'change-admin-password')
  await page.getByRole('button', { name: '登录' }).click()

  await expect(page).toHaveURL(/\/admin\/applications/)

  await page.goto('/admin/settings')
  await page.getByLabel('门户名称').fill('Internal AI Hub')
  await page.getByRole('button', { name: '保存设置' }).click()

  await page.goto('/admin/categories')
  await page.getByPlaceholder('分类名称').fill('Writing')
  await page.getByPlaceholder('分类编码').fill(`writing-${Date.now()}`)
  await page.getByRole('button', { name: '保存分类' }).click()

  await page.goto('/admin/tags')
  await page.getByPlaceholder('标签名称').fill('Report')
  await page.getByPlaceholder('标签编码').fill(`report-${Date.now()}`)
  await page.getByRole('button', { name: '保存标签' }).click()

  await page.goto('/admin/applications')
  await page.getByLabel('名称').fill('Report Bot')
  await page.getByLabel('入口 URL').fill('https://ai.example.com/report')
  await page.getByLabel('状态').selectOption('published')
  await page.getByRole('button', { name: '保存应用' }).click()
  await expect(page.getByText('Report Bot')).toBeVisible()

  await page.goto('/admin/recommendations')
  await page.getByRole('button', { name: '设为推荐' }).first().click()

  await page.goto('/')
  await expect(page.getByRole('heading', { name: 'Internal AI Hub' })).toBeVisible()
  await page.getByPlaceholder('搜索应用名称、简介、标签或场景').fill('Report')
  await expect(page.getByText('Report Bot')).toBeVisible()
  await page.getByLabel('收藏应用').first().click()
  await page.reload()
  await page.getByText('收藏').click()
  await expect(page.getByText('Report Bot')).toBeVisible()
  await page.getByText('Report Bot').click()
  await expect(page.getByRole('link', { name: '打开应用' })).toHaveAttribute(
    'href',
    'https://ai.example.com/report'
  )
})
