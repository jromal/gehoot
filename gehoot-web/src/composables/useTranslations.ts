import { ref } from 'vue'

const locales: Record<string, Record<string, string>> = {}

export function loadTranslations(lang: string, dict: Record<string, string>) {
  locales[lang] = dict
}

export function useTranslations(lang: string) {
  const current = ref(lang)
  function t(key: string) {
    return locales[current.value]?.[key] ?? locales['en']?.[key] ?? key
  }
  function setLanguage(lang: string) {
    current.value = lang
  }
  return { t, setLanguage, current }
}
