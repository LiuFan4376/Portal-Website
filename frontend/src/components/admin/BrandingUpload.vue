<template>
  <label class="upload-control">
    <span>{{ label }}</span>
    <input type="file" accept=".png,.jpg,.jpeg,.webp,.svg" @change="handleChange">
  </label>
</template>

<script setup lang="ts">
import { uploadBranding } from '@/api/admin'

defineProps<{
  label: string
}>()

const emit = defineEmits<{
  uploaded: [url: string]
}>()

async function handleChange(event: Event) {
  const input = event.target as HTMLInputElement
  const file = input.files?.[0]
  if (!file) return
  const response = await uploadBranding(file)
  emit('uploaded', response.url)
}
</script>

<style scoped>
.upload-control {
  display: grid;
  gap: 6px;
  color: #4b5563;
  font-size: 13px;
}

input {
  border: 1px solid #d1d5db;
  border-radius: 8px;
  padding: 8px;
  background: #ffffff;
}
</style>
