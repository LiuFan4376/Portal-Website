<template>
  <section class="admin-page">
    <div class="page-header">
      <div>
        <p>Catalog</p>
        <h2>应用管理</h2>
      </div>
      <input v-model="keyword" placeholder="筛选应用">
    </div>

    <div class="panel">
      <ApplicationForm :categories="categories" @save="handleSave" />
    </div>

    <table>
      <thead>
        <tr>
          <th>名称</th>
          <th>分类</th>
          <th>状态</th>
          <th>推荐</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="app in filteredApps" :key="app.id">
          <td>{{ app.name }}</td>
          <td>{{ app.category?.name || '-' }}</td>
          <td>{{ statusLabel(app.status) }}</td>
          <td>{{ app.is_featured ? '是' : '否' }}</td>
        </tr>
      </tbody>
    </table>
  </section>
</template>

<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import ApplicationForm from '@/components/admin/ApplicationForm.vue'
import { getAdminApplications, getAdminCategories, saveApplication } from '@/api/admin'
import type { ApplicationSummary, Category } from '@/api/types'

const applications = ref<ApplicationSummary[]>([])
const categories = ref<Category[]>([])
const keyword = ref('')

const filteredApps = computed(() => {
  const term = keyword.value.trim().toLowerCase()
  if (!term) return applications.value
  return applications.value.filter((app) => app.name.toLowerCase().includes(term))
})

async function load() {
  const [appResponse, categoryResponse] = await Promise.all([getAdminApplications(), getAdminCategories()])
  applications.value = appResponse.items
  categories.value = categoryResponse
}

async function handleSave(payload: Record<string, unknown>) {
  await saveApplication(payload)
  await load()
}

function statusLabel(status: string) {
  return {
    draft: '草稿',
    published: '上架',
    offline: '下线'
  }[status] || status
}

onMounted(() => {
  void load()
})
</script>

<style scoped>
.admin-page {
  display: grid;
  gap: 18px;
  padding: 24px;
}

.page-header {
  display: flex;
  align-items: end;
  justify-content: space-between;
}

p,
h2 {
  margin: 0;
}

p {
  color: #64748b;
  font-size: 13px;
}

.panel,
table {
  border: 1px solid #e5e7eb;
  border-radius: 8px;
  background: #ffffff;
}

.panel {
  padding: 18px;
}

table {
  width: 100%;
  border-collapse: collapse;
  overflow: hidden;
}

th,
td {
  border-bottom: 1px solid #e5e7eb;
  padding: 12px;
  text-align: left;
}

tr:last-child td {
  border-bottom: 0;
}

input {
  height: 36px;
  border: 1px solid #d1d5db;
  border-radius: 8px;
  padding: 0 10px;
}
</style>
