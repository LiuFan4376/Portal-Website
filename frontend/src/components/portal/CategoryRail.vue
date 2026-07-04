<template>
  <aside class="category-rail">
    <button
      v-for="item in items"
      :key="item.id"
      type="button"
      :class="{ active: item.id === selectedId }"
      @click="$emit('select', item.id)"
    >
      <span>{{ item.name }}</span>
      <span v-if="item.count !== undefined" class="count">{{ item.count }}</span>
    </button>
  </aside>
</template>

<script setup lang="ts">
export interface CategoryRailItem {
  id: string
  name: string
  count?: number
}

defineProps<{
  items: CategoryRailItem[]
  selectedId: string
}>()

defineEmits<{
  select: [id: string]
}>()
</script>

<style scoped>
.category-rail {
  display: grid;
  align-content: start;
  gap: 6px;
  padding: 16px;
  border-right: 1px solid #e5e7eb;
  background: rgba(255, 255, 255, 0.86);
}

button {
  display: flex;
  align-items: center;
  justify-content: space-between;
  min-height: 36px;
  border: 0;
  border-radius: 8px;
  padding: 0 10px;
  background: transparent;
  color: #374151;
  cursor: pointer;
  text-align: left;
}

button.active {
  background: #111827;
  color: #ffffff;
}

.count {
  color: inherit;
  opacity: 0.72;
  font-size: 12px;
}
</style>
