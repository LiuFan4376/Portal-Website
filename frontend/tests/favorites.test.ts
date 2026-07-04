import { createPinia, setActivePinia } from 'pinia'
import { beforeEach, describe, expect, it } from 'vitest'
import { useFavoritesStore } from '../src/stores/favorites'

describe('favorites store', () => {
  beforeEach(() => {
    localStorage.clear()
    setActivePinia(createPinia())
  })

  it('toggles and persists favorite app ids', () => {
    const store = useFavoritesStore()

    store.toggle('app-1')

    expect(store.isFavorite('app-1')).toBe(true)
    expect(JSON.parse(localStorage.getItem('ai-portal:favorites') || '[]')).toEqual(['app-1'])

    store.toggle('app-1')

    expect(store.isFavorite('app-1')).toBe(false)
  })
})
