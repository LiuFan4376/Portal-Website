<template>
  <section class="admin-page">
    <h2>标签管理</h2>
    <TagForm @save="handleSave" />
    <table>
      <tbody>
        <tr v-for="tag in tags" :key="tag.id">
          <td>{{ tag.name }}</td>
          <td>{{ tag.code }}</td>
          <td><span class="swatch" :style="{ background: tag.color || '#e5e7eb' }" /></td>
        </tr>
      </tbody>
    </table>
  </section>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue'
import TagForm from '@/components/admin/TagForm.vue'
import { getAdminTags, saveTag } from '@/api/admin'
import type { Tag } from '@/api/types'

const tags = ref<Tag[]>([])

async function load() {
  tags.value = await getAdminTags()
}

async function handleSave(payload: Record<string, unknown>) {
  await saveTag(payload)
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

.swatch {
  display: block;
  width: 28px;
  height: 18px;
  border-radius: 4px;
}
</style>
