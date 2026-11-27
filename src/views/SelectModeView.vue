<template>
  <div class="screen active">
    <h2>{{ modeTitle }}</h2>
    <div class="selection-grid">
      <div v-for="m in modes" :key="m" class="card" @click="selectMode(m)">
        <h3>{{ m.charAt(0).toUpperCase() + m.slice(1) }}</h3>
        <p>{{ modeDesc(m) }}</p>
      </div>
    </div>
    <button class="btn secondary" @click="router.go(-1)" style="margin-top:1rem">Back</button>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { CATS_COUNTRIES, CATS_CITIES } from '@/data/categories'

const route = useRoute()
const router = useRouter()
const dataset = route.params.dataset as string
const categoryKey = route.params.category as string

const allCats = dataset === 'countries' ? CATS_COUNTRIES : CATS_CITIES
const category = allCats.find((c: any) => c.key === categoryKey)!
const modes = category.modes

const modeTitle = computed(() => `${category.label} — select game mode`)

const modeDesc = (m: string) => {
  const d: Record<string, string> = {
    assign: 'See a value → pick the country/city',
    guess: 'See a country/city → pick the value',
    sort: 'Drag items into order',
    compare: 'A vs B — which is bigger?'
  }
  return d[m] || m
}

const selectMode = (m: string) => {
  router.push(`/quiz/${dataset}/${categoryKey}/${m}`)
}
</script>

<style scoped>
.selection-grid {
  max-width: 420px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 1rem;
}
@media (max-width: 480px) {
  .selection-grid { grid-template-columns: 1fr; }
}
.card {
  margin-bottom: 0;
}
</style>
