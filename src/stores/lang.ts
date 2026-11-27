import { defineStore } from 'pinia'

export const useLangStore = defineStore('lang', {
  state: () => ({
    lang: 'en',
    available: ['en', 'es', 'de']
  }),
  actions: {
    setLang(lang: string) {
      this.lang = lang
    }
  },
  getters: {
    currentLang: (state) => state.lang
  }
})
