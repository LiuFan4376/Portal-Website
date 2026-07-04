<template>
  <section class="admin-page">
    <h2>分类管理</h2>
    <CategoryForm @save="handleSave" />
    <table>
      <tbody>
        <tr v-for="category in categories" :key="category.id">
          <td>{{ category.name }}</td>
          <td>{{ category.code }}</td>
          <td>{{ category.sort_order }}</td>
        </tr>
      </tbody>
    </table>
  </section>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue'
import CategoryForm from '@/components/admin/CategoryForm.vue'
import { getAdminCategories, saveCategory } from '@/api/admin'
import type { Category } from '@/api/types'

const categories = ref<Category[]>([])

async function load() {
  categories.value = await getAdminCategories()
}

async function handleSave(payload: Record<string, unknown>) {
  await saveCategory(payload)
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

td {
  border-bottom: 1px solid #e5e7eb;
  padding: 12px;
}
</style>
