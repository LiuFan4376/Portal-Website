<template>
  <main class="portal-page" :style="pageStyle">
    <header class="portal-header">
      <div class="brand">
        <img v-if="settings.logo_url" :src="settings.logo_url" alt="">
        <div v-else class="brand-mark">AI</div>
        <h1>{{ settings.portal_name }}</h1>
      </div>
      <PortalSearch v-model="keyword" />
    </header>

    <section class="workspace">
      <CategoryRail :items="railItems" :selected-id="selectedCategory" @select="selectedCategory = $event" />

      <section class="content">
        <div class="content-header">
          <div>
            <p>应用目录</p>
            <h2>{{ activeTitle }}</h2>
          </div>
          <span>{{ filteredApps.length }} 个应用</span>
        </div>

        <p v-if="loading" class="status">应用加载中...</p>
        <p v-else-if="error" class="status error">{{ error }}</p>
        <PortalEmptyState v-else-if="filteredApps.length === 0" />
        <div v-else class="app-grid">
          <ApplicationCard
            v-for="app in filteredApps"
            :key="app.id"
            :app="app"
            :favorite="favorites.isFavorite(app.id)"
            @open="openDrawer"
            @toggle-favorite="favorites.toggle"
          />
        </div>
      </section>
    </section>

    <ApplicationDrawer :app="selectedApp" @close="selectedApp = null" />
  </main>
</template>

<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'
import ApplicationCard from '@/components/portal/ApplicationCard.vue'
import ApplicationDrawer from '@/components/portal/ApplicationDrawer.vue'
import CategoryRail, { type CategoryRailItem } from '@/components/portal/CategoryRail.vue'
import PortalEmptyState from '@/components/portal/PortalEmptyState.vue'
import PortalSearch from '@/components/portal/PortalSearch.vue'
import { getApplication, getApplications, getCategories } from '@/api/public'
import type { ApplicationDetail, ApplicationSummary, Category } from '@/api/types'
import { useFavoritesStore } from '@/stores/favorites'
import { usePortalSettingsStore } from '@/stores/portalSettings'

const favorites = useFavoritesStore()
const portalSettings = usePortalSettingsStore()

const applications = ref<ApplicationSummary[]>([])
const categories = ref<Category[]>([])
const keyword = ref('')
const selectedCategory = ref('all')
const selectedApp = ref<ApplicationDetail | null>(null)
const loading = ref(false)
const error = ref('')

const settings = computed(() => portalSettings.settings)

const pageStyle = computed(() => {
  if (settings.value.background_type === 'image' && settings.value.background_image_url) {
    return { backgroundImage: `linear-gradient(rgba(246,247,249,.88), rgba(246,247,249,.88)), url(${settings.value.background_image_url})` }
  }
  if (settings.value.background_color) {
    return { background: settings.value.background_color }
  }
  return {}
})

const railItems = computed<CategoryRailItem[]>(() => [
  { id: 'all', name: '全部', count: applications.value.length },
  { id: 'featured', name: '推荐', count: applications.value.filter((app) => app.is_featured).length },
  { id: 'favorites', name: '收藏', count: applications.value.filter((app) => favorites.isFavorite(app.id)).length },
  ...categories.value.map((category) => ({
    id: category.id,
    name: category.name,
    count: applications.value.filter((app) => app.category?.id === category.id).length
  }))
])

const activeTitle = computed(() => railItems.value.find((item) => item.id === selectedCategory.value)?.name || '全部')

const filteredApps = computed(() => {
  if (selectedCategory.value === 'featured') {
    return applications.value.filter((app) => app.is_featured)
  }
  if (selectedCategory.value === 'favorites') {
    return applications.value.filter((app) => favorites.isFavorite(app.id))
  }
  if (selectedCategory.value === 'all') {
    return applications.value
  }
  return applications.value.filter((app) => app.category?.id === selectedCategory.value)
})

async function loadApplications() {
  loading.value = true
  error.value = ''
  try {
    const [appResponse, categoryResponse] = await Promise.all([
      getApplications({ keyword: keyword.value || undefined }),
      getCategories()
    ])
    applications.value = appResponse.items
    categories.value = categoryResponse
  } catch {
    error.value = '应用列表加载失败，请稍后重试。'
  } finally {
    loading.value = false
  }
}

async function openDrawer(app: ApplicationSummary) {
  selectedApp.value = await getApplication(app.id)
}

watch(keyword, () => {
  void loadApplications()
})

onMounted(() => {
  void portalSettings.load()
  void loadApplications()
})
</script>

<style scoped>
.portal-page {
  min-width: 1180px;
  min-height: 100vh;
  background: #f6f7f9;
  background-size: cover;
  color: #111827;
}

.portal-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 88px;
  padding: 0 28px;
  border-bottom: 1px solid #e5e7eb;
  background: rgba(255, 255, 255, 0.9);
}

.brand {
  display: flex;
  align-items: center;
  gap: 12px;
}

.brand img,
.brand-mark {
  width: 42px;
  height: 42px;
  border-radius: 8px;
}

.brand img {
  object-fit: contain;
}

.brand-mark {
  display: grid;
  place-items: center;
  background: #111827;
  color: #ffffff;
  font-weight: 700;
}

h1,
h2,
p {
  margin: 0;
}

h1 {
  font-size: 22px;
}

.workspace {
  display: grid;
  grid-template-columns: 220px 1fr;
  min-height: calc(100vh - 88px);
}

.content {
  padding: 24px 28px;
}

.content-header {
  display: flex;
  align-items: end;
  justify-content: space-between;
  margin-bottom: 18px;
}

.content-header p,
.content-header span {
  color: #64748b;
  font-size: 13px;
}

.content-header h2 {
  margin-top: 4px;
  font-size: 24px;
}

.app-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
  gap: 16px;
}

.status {
  padding: 20px;
  border-radius: 8px;
  background: rgba(255, 255, 255, 0.86);
  color: #4b5563;
}

.error {
  color: #b91c1c;
}
</style>
