<template>
  <aside v-if="app" class="drawer" aria-label="应用详情">
    <div class="drawer-header">
      <div>
        <p class="eyebrow">{{ app.category?.name || '未分类' }}</p>
        <h2>{{ app.name }}</h2>
      </div>
      <button type="button" @click="$emit('close')">关闭</button>
    </div>
    <p>{{ app.description || '暂无简介' }}</p>
    <section>
      <h3>适用场景</h3>
      <p>{{ app.scenario || '暂无场景说明' }}</p>
    </section>
    <section>
      <h3>使用说明</h3>
      <p>{{ app.usage_guide || '暂无使用说明' }}</p>
    </section>
    <section class="tags">
      <span v-for="tag in app.tags" :key="tag.id">{{ tag.name }}</span>
    </section>
    <a class="open-link" :href="app.entry_url" target="_blank" rel="noreferrer">打开应用</a>
  </aside>
</template>

<script setup lang="ts">
import type { ApplicationDetail } from '@/api/types'

defineProps<{
  app: ApplicationDetail | null
}>()

defineEmits<{
  close: []
}>()
</script>

<style scoped>
.drawer {
  position: fixed;
  top: 0;
  right: 0;
  z-index: 20;
  display: grid;
  align-content: start;
  gap: 18px;
  width: 420px;
  height: 100vh;
  border-left: 1px solid #e5e7eb;
  padding: 24px;
  background: #ffffff;
  box-shadow: -16px 0 40px rgba(15, 23, 42, 0.14);
}

.drawer-header {
  display: flex;
  align-items: start;
  justify-content: space-between;
  gap: 16px;
}

.eyebrow,
h2,
h3,
p {
  margin: 0;
}

.eyebrow {
  color: #2563eb;
  font-size: 12px;
}

h2 {
  margin-top: 4px;
  color: #111827;
}

h3 {
  margin-bottom: 6px;
  color: #374151;
  font-size: 14px;
}

p {
  color: #4b5563;
  line-height: 1.6;
}

button {
  border: 1px solid #d1d5db;
  border-radius: 8px;
  padding: 6px 10px;
  background: #ffffff;
  cursor: pointer;
}

.tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.tags span {
  border-radius: 999px;
  background: #eef2ff;
  padding: 4px 10px;
  color: #3730a3;
  font-size: 12px;
}

.open-link {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: fit-content;
  min-width: 120px;
  height: 40px;
  border-radius: 8px;
  background: #111827;
  color: #ffffff;
  text-decoration: none;
}
</style>
