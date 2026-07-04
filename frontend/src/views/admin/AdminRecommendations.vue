<template>
  <section class="admin-page">
    <h2>推荐配置</h2>
    <table>
      <thead>
        <tr>
          <th>应用</th>
          <th>推荐</th>
          <th>排序</th>
          <th>操作</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="app in applications" :key="app.id">
          <td>{{ app.name }}</td>
          <td>{{ app.is_featured ? '是' : '否' }}</td>
          <td><input v-model.number="orders[app.id]" type="number"></td>
          <td>
            <button type="button" @click="save(app.id, !app.is_featured)">
              {{ app.is_featured ? '取消推荐' : '设为推荐' }}
            </button>
          </td>
        </tr>
      </tbody>
    </table>
  </section>
</template>

<script setup lang="ts">
import { onMounted, reactive, ref } from 'vue'
import { getAdminApplications, patchApplicationFeatured } from '@/api/admin'
import type { ApplicationSummary } from '@/api/types'

const applications = ref<ApplicationSummary[]>([])
const orders = reactive<Record<string, number>>({})

async function load() {
  const response = await getAdminApplications()
  applications.value = response.items
  for (const app of response.items) {
    orders[app.id] = app.featured_order
  }
}

async function save(id: string, featured: boolean) {
  await patchApplicationFeatured(id, featured, orders[id] || 0)
  await load()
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

h2 {
  margin: 0;
}

table {
  width: 100%;
  border: 1px solid #e5e7eb;
  border-radius: 8px;
  border-collapse: collapse;
  background: #ffffff;
}

th,
td {
  border-bottom: 1px solid #e5e7eb;
  padding: 12px;
  text-align: left;
}

input {
  width: 90px;
  height: 34px;
  border: 1px solid #d1d5db;
  border-radius: 8px;
  padding: 0 8px;
}

button {
  border: 1px solid #d1d5db;
  border-radius: 8px;
  padding: 7px 10px;
  background: #ffffff;
  cursor: pointer;
}
</style>
