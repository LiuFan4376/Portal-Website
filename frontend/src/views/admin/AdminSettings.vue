<template>
  <section class="admin-page">
    <div>
      <p>Branding</p>
      <h2>门户设置</h2>
    </div>

    <form class="settings-form" @submit.prevent="save">
      <label>
        <span>门户名称</span>
        <input v-model="form.portal_name" required>
      </label>
      <BrandingUpload label="上传 Logo" @uploaded="form.logo_url = $event" />
      <label>
        <span>背景类型</span>
        <select v-model="form.background_type">
          <option value="color">颜色</option>
          <option value="image">图片</option>
        </select>
      </label>
      <label v-if="form.background_type === 'color'">
        <span>背景颜色</span>
        <input v-model="form.background_color" type="color">
      </label>
      <BrandingUpload v-if="form.background_type === 'image'" label="上传背景图" @uploaded="form.background_image_url = $event" />
      <button type="submit">保存设置</button>
    </form>

    <div class="preview" :style="previewStyle">
      <img v-if="form.logo_url" :src="form.logo_url" alt="">
      <div v-else class="mark">AI</div>
      <strong>{{ form.portal_name || 'AI Portal' }}</strong>
    </div>
  </section>
</template>

<script setup lang="ts">
import { computed, onMounted, reactive } from 'vue'
import BrandingUpload from '@/components/admin/BrandingUpload.vue'
import { getAdminSettings, savePortalSettings } from '@/api/admin'
import type { PortalSettings } from '@/api/types'

const form = reactive<PortalSettings>({
  portal_name: 'AI Portal',
  logo_url: null,
  background_type: 'color',
  background_image_url: null,
  background_color: '#f6f7f9'
})

const previewStyle = computed(() => {
  if (form.background_type === 'image' && form.background_image_url) {
    return { backgroundImage: `linear-gradient(rgba(255,255,255,.82), rgba(255,255,255,.82)), url(${form.background_image_url})` }
  }
  return { background: form.background_color || '#f6f7f9' }
})

async function load() {
  Object.assign(form, await getAdminSettings())
}

async function save() {
  if (!form.portal_name.trim()) return
  await savePortalSettings({ ...form })
}

onMounted(() => {
  void load()
})
</script>

<style scoped>
.admin-page {
  display: grid;
  grid-template-columns: 420px 1fr;
  gap: 24px;
  padding: 24px;
}

.admin-page > div:first-child {
  grid-column: 1 / -1;
}

p,
h2 {
  margin: 0;
}

p {
  color: #64748b;
  font-size: 13px;
}

.settings-form {
  display: grid;
  gap: 14px;
  border: 1px solid #e5e7eb;
  border-radius: 8px;
  padding: 18px;
  background: #ffffff;
}

label {
  display: grid;
  gap: 6px;
  color: #4b5563;
  font-size: 13px;
}

input,
select {
  height: 38px;
  border: 1px solid #d1d5db;
  border-radius: 8px;
  padding: 0 10px;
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

.preview {
  display: flex;
  align-items: center;
  gap: 14px;
  min-height: 220px;
  border: 1px solid #e5e7eb;
  border-radius: 8px;
  padding: 24px;
  background-size: cover;
}

.preview img,
.mark {
  width: 48px;
  height: 48px;
  border-radius: 8px;
}

.preview img {
  object-fit: contain;
}

.mark {
  display: grid;
  place-items: center;
  background: #111827;
  color: #ffffff;
  font-weight: 700;
}
</style>
