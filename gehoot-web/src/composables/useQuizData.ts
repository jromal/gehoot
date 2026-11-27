import { ref, onMounted } from 'vue'

export function useQuizData<T>(url: string) {
  const data = ref<T[] | null>(null)
  const loading = ref(true)
  const error = ref<string | null>(null)

  onMounted(async () => {
    try {
      const res = await fetch(url)
      if (!res.ok) throw new Error(`Failed to load ${url}`)
      data.value = await res.json()
    } catch (e) {
      error.value = e instanceof Error ? e.message : String(e)
    } finally {
      loading.value = false
    }
  })

  return { data, loading, error }
}
