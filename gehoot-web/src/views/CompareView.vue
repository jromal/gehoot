<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import { useGameStore } from '../stores/game'
import { useSettingsStore } from '../stores/settings'
import { useTranslations } from '../composables/useTranslations'
import { useQuizData } from '../composables/useQuizData'
import { useRouter } from 'vue-router'
import type { Country } from '../types/country'

const game = useGameStore()
const settings = useSettingsStore()
const t = useTranslations(settings.language)
const router = useRouter()
watch(() => settings.language, (lang) => t.setLanguage(lang))

const { data: countries, loading, error } = useQuizData<Country>('/data/countries.json')

const category = 'surface'
const pair = computed(() => {
  const pool = [...(countries.value ?? [])].sort(() => 0.5 - Math.random()).slice(0, 2)
  return pool.sort((a: Country, b: Country) => b.data[category] - a.data[category])
})
const picked = ref<'left' | 'right' | null>(null)

const leftCorrect = computed(() =>
  picked.value === 'left' && pair.value[0] && pair.value[1] && pair.value[0].data[category] > pair.value[1].data[category]
)
const rightCorrect = computed(() =>
  picked.value === 'right' && pair.value[0] && pair.value[1] && pair.value[1].data[category] > pair.value[0].data[category]
)
const answerCorrect = computed(() =>
  picked.value && pair.value[0] && pair.value[1]
    ? picked.value === 'left'
      ? pair.value[0].data[category] > pair.value[1].data[category]
      : pair.value[1].data[category] > pair.value[0].data[category]
    : false
)

function pick(side: 'left' | 'right') {
  if (picked.value) return
  picked.value = side
  game.setAnswer(0, answerCorrect.value)
}

function handleNext() {
  game.next()
  picked.value = null
  if (game.currentIndex >= (countries.value?.length ?? 0)) {
    router.push('/gameover')
  }
}
</script>

<template>
  <div class="compare">
    <div v-if="loading">Loading…</div>
    <div v-else-if="error">{{ error }}</div>
    <div v-else>
      <h2>{{ t.t('compare') }}</h2>
      <p>{{ t.t('surface') }}</p>

      <div v-if="picked" class="feedback" :class="answerCorrect ? 'correct' : 'wrong'">
        {{ answerCorrect ? t.t('yes') : t.t('no') }}! {{ pair[0]?.name }}: {{ pair[0]?.data.surface }}, {{ pair[1]?.name }}: {{ pair[1]?.data.surface }}.
      </div>

      <div class="cards">
        <div
          class="card"
          :class="{
            chosen: picked === 'left',
            correct: leftCorrect,
          }"
        >
          <div class="card-name">{{ pair[0]?.name }}</div>
          <div class="card-value">{{ pair[0]?.data.surface }}</div>
          <button class="pick" @click="pick('left')" :disabled="picked !== null || loading">{{ t.t('pick') }}</button>
        </div>
        <div
          class="card"
          :class="{
            chosen: picked === 'right',
            correct: rightCorrect,
          }"
        >
          <div class="card-name">{{ pair[1]?.name }}</div>
          <div class="card-value">{{ pair[1]?.data.surface }}</div>
          <button class="pick" @click="pick('right')" :disabled="picked !== null || loading">{{ t.t('pick') }}</button>
        </div>
      </div>

      <div v-if="picked" class="nav">
        <button class="primary" @click="handleNext">{{ t.t('next') }}</button>
      </div>

      <p class="score">Score: {{ game.score }}</p>
      <p class="progress">Progress: {{ game.currentIndex + 1 }} / {{ (countries ?? []).length }}</p>
    </div>
  </div>
</template>

<style scoped>
.compare {
  text-align: center;
  padding: 24px 16px;
  max-width: 420px;
  margin: 0 auto;
}
h2 {
  font-size: 1.5rem;
  margin-bottom: 8px;
}
.feedback {
  margin: 12px 0;
  padding: 10px;
  border-radius: 8px;
  font-weight: 600;
  font-size: 0.95rem;
}
.feedback.correct {
  background: #ecfdf5;
  color: #16a34a;
  border: 1px solid #bbf7d0;
}
.feedback.wrong {
  background: #fef2f2;
  color: #dc2626;
  border: 1px solid #fecaca;
}
.cards {
  display: flex;
  gap: 12px;
  justify-content: center;
  margin-bottom: 16px;
}
.card {
  border: 1px solid #e5e7eb;
  border-radius: 12px;
  padding: 16px;
  width: 170px;
  background: #fff;
}
.card-name {
  font-weight: 700;
  font-size: 1.1rem;
  margin-bottom: 6px;
}
.card-value {
  font-size: 0.9rem;
  color: #6b7280;
  margin-bottom: 10px;
}
.pick {
  width: 100%;
  padding: 8px;
  border: 1px solid #2563eb;
  background: #2563eb;
  color: #fff;
  border-radius: 6px;
  cursor: pointer;
  font-size: 0.9rem;
}
.pick:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}
.chosen.correct {
  border-color: #16a34a;
  background: #ecfdf5;
}
.chosen.wrong {
  border-color: #dc2626;
  background: #fef2f2;
}
.nav {
  margin-top: 16px;
}
.primary {
  background: #2563eb;
  color: #fff;
  border-color: #2563eb;
  padding: 10px 20px;
  border-radius: 8px;
  font-size: 1rem;
  cursor: pointer;
}
.primary:hover:not(:disabled) {
  background: #1d4ed8;
}
.score,
.progress {
  color: #6b7280;
  font-size: 0.9rem;
  margin-top: 8px;
}
</style>
