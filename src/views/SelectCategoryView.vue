<template>
  <div class="screen active">
    <h2>{{ catTitle }}</h2>
    <div class="selection-grid">
      <div v-for="cat in categories" :key="cat.key" class="card" @click="selectCategory(cat)">
        <h3>{{ cat.label }}</h3>
        <p>{{ cat.type }} · {{ cat.modes.join(', ') }}</p>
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

const categories = computed(() => dataset === 'countries' ? CATS_COUNTRIES : CATS_CITIES)
const catTitle = computed(() => `${dataset === 'countries' ? 'Countries' : 'Cities'} — select category`)

const selectCategory = (cat: any) => {
  router.push(`/select/mode/${dataset}/${cat.key}`)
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
.selection-grid.grid-1 {
  grid-template-columns: 1fr;
}
@media (max-width: 480px) {
  .selection-grid { grid-template-columns: 1fr; }
}
.card {
  margin-bottom: 0;
}
</style>
