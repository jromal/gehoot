import { defineStore } from 'pinia'

export const useSettingsStore = defineStore('settings', {
  state: () => ({
    language: 'en' as 'en' | 'es' | 'de',
  }),
  actions: {
    setLanguage(lang: 'en' | 'es' | 'de') {
      this.language = lang
    },
  },
})
