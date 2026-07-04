<template>
  <form class="inline-form" @submit.prevent="submit">
    <input v-model="form.name" placeholder="标签名称" required>
    <input v-model="form.code" placeholder="标签编码" required>
    <input v-model="form.color" type="color" aria-label="标签颜色">
    <label>
      <input v-model="form.is_active" type="checkbox">
      启用
    </label>
    <button type="submit">保存标签</button>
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
  color: '#2563eb',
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
  grid-template-columns: 1fr 1fr 80px 90px 120px;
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
