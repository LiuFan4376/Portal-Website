import { defineStore } from 'pinia'

const FAVORITES_KEY = 'ai-portal:favorites'

function readFavorites() {
  try {
    const parsed = JSON.parse(localStorage.getItem(FAVORITES_KEY) || '[]')
    return Array.isArray(parsed) ? parsed.filter((item): item is string => typeof item === 'string') : []
  } catch {
    return []
  }
}

export const useFavoritesStore = defineStore('favorites', {
  state: () => ({
    ids: readFavorites()
  }),
  actions: {
    toggle(id: string) {
      if (this.ids.includes(id)) {
        this.ids = this.ids.filter((item) => item !== id)
      } else {
        this.ids = [...this.ids, id]
      }
      localStorage.setItem(FAVORITES_KEY, JSON.stringify(this.ids))
    },
    isFavorite(id: string) {
      return this.ids.includes(id)
    }
  }
})
