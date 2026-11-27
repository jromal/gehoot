<script setup lang="ts">
import { computed, watch } from 'vue'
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

const currentIndex = computed(() => game.currentIndex)
const current = computed(() => (countries.value ?? [])[currentIndex.value] ?? null)
const correctName = computed(() => current.value?.name ?? '')

const options = computed(() => {
  if (!current.value) return []
  const others = (countries.value ?? [])
    .filter((c: Country) => c.id !== current.value.id)
    .sort(() => 0.5 - Math.random())
    .slice(0, 3)
    .map((c: Country) => c.name)
  return [...others, correctName.value].sort(() => 0.5 - Math.random())
})

function pick(optionName: string) {
  if (!current.value || game.submitted) return
  const isCorrect = optionName === correctName.value
  game.setAnswer(0, isCorrect)
}

function handleNext() {
  game.next()
  if (game.currentIndex >= (countries.value?.length ?? 0)) {
    router.push('/gameover')
  }
}
</script>

<template>
  <div class="guess">
    <div v-if="loading">Loading…</div>
    <div v-else-if="error">{{ error }}</div>
    <div v-else>
      <h2>{{ t.t('guess') }}</h2>
      <p v-if="current">
        Which country has a population of about {{ current.data.population }} million?
      </p>

      <div v-if="game.submitted && current" class="feedback" :class="game.lastCorrect ? 'correct' : 'wrong'">
        {{ game.lastCorrect ? t.t('yes') : t.t('no') }}! The answer is {{ correctName }}.
      </div>

      <div class="options">
        <button
          v-for="opt in options"
          :key="opt"
          @click="pick(opt)"
          :disabled="game.submitted || loading"
          :class="{
            'selected-correct': game.submitted && opt === correctName && game.lastCorrect,
            'selected-wrong': game.submitted && opt === correctName && !game.lastCorrect,
          }"
        >
          {{ opt }}
        </button>
      </div>

      <div class="nav" v-if="game.submitted && current">
        <button class="primary" @click="handleNext">{{ t.t('next') }}</button>
      </div>

      <p class="score">Score: {{ game.score }}</p>
      <p class="progress">Progress: {{ game.currentIndex + 1 }} / {{ (countries ?? []).length }}</p>
    </div>
  </div>
</template>

<style scoped>
.guess {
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
.options {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
  margin-bottom: 16px;
}
button {
  padding: 10px;
  border: 1px solid #e5e7eb;
  background: #fff;
  border-radius: 8px;
  cursor: pointer;
  font-size: 0.9rem;
}
button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}
button:hover:not(:disabled) {
  background: #f3f4f6;
}
.selected-correct {
  border-color: #16a34a;
  background: #ecfdf5;
  color: #16a34a;
}
.selected-wrong {
  border-color: #dc2626;
  background: #fef2f2;
  color: #dc2626;
}
.nav {
  margin-top: 16px;
}
.primary {
  background: #2563eb;
  color: #fff;
  border-color: #2563eb;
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
