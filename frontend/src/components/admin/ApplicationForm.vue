<template>
  <form class="admin-form" @submit.prevent="submit">
    <label>
      <span>名称</span>
      <input v-model="form.name" required>
    </label>
    <label>
      <span>入口 URL</span>
      <input v-model="form.entry_url" type="url" required>
    </label>
    <label>
      <span>简介</span>
      <textarea v-model="form.description" rows="3" />
    </label>
    <label>
      <span>分类</span>
      <select v-model="form.category_id">
        <option value="">未分类</option>
        <option v-for="category in categories" :key="category.id" :value="category.id">{{ category.name }}</option>
      </select>
    </label>
    <label>
      <span>适用场景</span>
      <input v-model="form.scenario">
    </label>
    <label>
      <span>使用说明</span>
      <textarea v-model="form.usage_guide" rows="4" />
    </label>
    <div class="row">
      <label>
        <span>状态</span>
        <select v-model="form.status">
          <option value="draft">草稿</option>
          <option value="published">上架</option>
          <option value="offline">下线</option>
        </select>
      </label>
      <label>
        <span>排序</span>
        <input v-model.number="form.sort_order" type="number">
      </label>
      <label class="checkbox">
        <input v-model="form.is_featured" type="checkbox">
        <span>推荐</span>
      </label>
    </div>
    <p v-if="error" class="error">{{ error }}</p>
    <button type="submit">保存应用</button>
  </form>
</template>

<script setup lang="ts">
import { reactive, ref } from 'vue'
import type { Category } from '@/api/types'

const props = defineProps<{
  categories: Category[]
}>()

const emit = defineEmits<{
  save: [payload: Record<string, unknown>]
}>()

const error = ref('')
const form = reactive({
  name: '',
  entry_url: '',
  description: '',
  category_id: '',
  scenario: '',
  usage_guide: '',
  status: 'draft',
  sort_order: 0,
  is_featured: false,
  featured_order: 0
})

function submit() {
  if (!form.name.trim()) {
    error.value = '应用名称不能为空'
    return
  }
  if (!form.entry_url.startsWith('http://') && !form.entry_url.startsWith('https://')) {
    error.value = '入口 URL 必须以 http:// 或 https:// 开头'
    return
  }
  error.value = ''
  emit('save', {
    ...form,
    category_id: form.category_id || null,
    tag_ids: []
  })
}

defineExpose({ form, submit })
</script>

<style scoped>
.admin-form {
  display: grid;
  gap: 14px;
}

label {
  display: grid;
  gap: 6px;
  color: #4b5563;
  font-size: 13px;
}

input,
textarea,
select {
  border: 1px solid #d1d5db;
  border-radius: 8px;
  padding: 8px 10px;
  color: #111827;
}

.row {
  display: grid;
  grid-template-columns: 1fr 120px 120px;
  gap: 12px;
  align-items: end;
}

.checkbox {
  display: flex;
  align-items: center;
  height: 38px;
}

button {
  width: fit-content;
  border: 0;
  border-radius: 8px;
  padding: 9px 14px;
  background: #111827;
  color: #ffffff;
  cursor: pointer;
}

.error {
  margin: 0;
  color: #b91c1c;
  font-size: 13px;
}
</style>
