<template>
  <label class="portal-search">
    <span>搜索</span>
    <input
      :value="modelValue"
      type="search"
      placeholder="搜索应用名称、简介、标签或场景"
      @input="$emit('update:modelValue', ($event.target as HTMLInputElement).value)"
    >
  </label>
</template>

<script setup lang="ts">
defineProps<{
  modelValue: string
}>()

defineEmits<{
  'update:modelValue': [value: string]
}>()
</script>

<style scoped>
.portal-search {
  display: grid;
  gap: 6px;
  color: #4b5563;
  font-size: 13px;
}

input {
  width: 420px;
  max-width: 100%;
  height: 40px;
  border: 1px solid #d1d5db;
  border-radius: 8px;
  padding: 0 14px;
  background: #ffffff;
  color: #111827;
}
</style>
