<template>
  <article class="app-card" @click="$emit('open', app)">
    <div class="card-header">
      <div class="icon">{{ initials }}</div>
      <button
        type="button"
        class="favorite"
        :aria-label="favorite ? '取消收藏' : '收藏应用'"
        @click.stop="$emit('toggleFavorite', app.id)"
      >
        {{ favorite ? '★' : '☆' }}
      </button>
    </div>
    <h3>{{ app.name }}</h3>
    <p>{{ app.description || '暂无简介' }}</p>
    <div class="meta">
      <span v-if="app.category">{{ app.category.name }}</span>
      <span v-if="app.scenario">{{ app.scenario }}</span>
    </div>
    <div class="tags">
      <span v-for="tag in app.tags" :key="tag.id">{{ tag.name }}</span>
    </div>
  </article>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import type { ApplicationSummary } from '@/api/types'

const props = defineProps<{
  app: ApplicationSummary
  favorite: boolean
}>()

defineEmits<{
  open: [app: ApplicationSummary]
  toggleFavorite: [id: string]
}>()

const initials = computed(() => props.app.name.slice(0, 2).toUpperCase())
</script>

<style scoped>
.app-card {
  display: grid;
  gap: 10px;
  min-height: 190px;
  border: 1px solid #e5e7eb;
  border-radius: 8px;
  padding: 16px;
  background: rgba(255, 255, 255, 0.94);
  cursor: pointer;
}

.card-header,
.meta,
.tags {
  display: flex;
  align-items: center;
  gap: 8px;
}

.card-header {
  justify-content: space-between;
}

.icon {
  display: grid;
  place-items: center;
  width: 38px;
  height: 38px;
  border-radius: 8px;
  background: #e0f2fe;
  color: #075985;
  font-weight: 700;
}

.favorite {
  border: 0;
  background: transparent;
  color: #b45309;
  cursor: pointer;
  font-size: 20px;
}

h3,
p {
  margin: 0;
}

h3 {
  color: #111827;
  font-size: 16px;
}

p,
.meta {
  color: #4b5563;
  font-size: 13px;
  line-height: 1.5;
}

.tags {
  flex-wrap: wrap;
}

.tags span,
.meta span {
  border-radius: 999px;
  background: #f3f4f6;
  padding: 3px 8px;
  font-size: 12px;
  color: #374151;
}
</style>
