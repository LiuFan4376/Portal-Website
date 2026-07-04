<template>
  <form class="inline-form" @submit.prevent="submit">
    <input v-model="form.name" placeholder="分类名称" required>
    <input v-model="form.code" placeholder="分类编码" required>
    <input v-model.number="form.sort_order" type="number" aria-label="排序">
    <label>
      <input v-model="form.is_active" type="checkbox">
      启用
    </label>
    <button type="submit">保存分类</button>
  </form>
</template>

<script setup lang="ts">
import { reactive } from 'vue'

const emit = defineEmits<{
  save: [payload: Record<string, unknown>]
}>()

const form = reactive({
  name: '',
  code: '',
  sort_order: 0,
  is_active: true
})

function submit() {
  if (!form.name.trim() || !form.code.trim()) {
    return
  }
  emit('save', { ...form })
}

defineExpose({ form, submit })
</script>

<style scoped>
.inline-form {
  display: grid;
  grid-template-columns: 1fr 1fr 100px 90px 120px;
  gap: 10px;
}

input,
button {
  height: 36px;
}

input {
  border: 1px solid #d1d5db;
  border-radius: 8px;
  padding: 0 10px;
}

label {
  display: flex;
  align-items: center;
  gap: 6px;
}

button {
  border: 0;
  border-radius: 8px;
  background: #111827;
  color: #ffffff;
  cursor: pointer;
}
</style>
