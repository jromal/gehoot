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

const category = 'population'
const items = computed(() => countries.value?.slice(0, 4) ?? [])
const ranks = ref([1, 2, 3, 4])

const correctOrder = computed(() =>
  [...items.value]
    .sort((a: Country, b: Country) => b.data[category] - a.data[category])
    .map((c: Country) => c.name)
)

function submit() {
  if (game.submitted) return
  const userOrder = items.value.map((_, i) => items.value[i].name)
  const allCorrect = userOrder.every((name, i) => name === correctOrder.value[i])
  game.setAnswer(0, allCorrect)
}

function handleNext() {
  game.next()
  ranks.value = [1, 2, 3, 4]
  if (game.currentIndex >= (countries.value?.length ?? 0)) {
    router.push('/gameover')
  }
}
</script>

<template>
  <div class="sort">
    <div v-if="loading">Loading…</div>
    <div v-else-if="error">{{ error }}</div>
    <div v-else>
      <h2>{{ t.t('sort') }}</h2>
      <p>{{ t.t('population') }} — highest → lowest</p>

      <div v-if="game.submitted" class="feedback" :class="game.lastCorrect ? 'correct' : 'wrong'">
        {{ game.lastCorrect ? t.t('yes') : t.t('no') }}! Correct order: {{ correctOrder.join(', ') }}.
      </div>

      <div
        v-for="(item, i) in items"
        :key="item.id"
        class="stim"
      >
        <div class="item-name">{{ item.name }}</div>
        <input
          class="rank"
          type="number"
          min="1"
          max="4"
          v-model.number="ranks[i]"
          :disabled="game.submitted || loading"
        />
      </div>

      <div v-if="!game.submitted" class="nav">
        <button class="primary" @click="submit">{{ t.t('submit') }}</button>
      </div>
      <div v-if="game.submitted" class="nav">
        <button class="primary" @click="handleNext">{{ t.t('next') }}</button>
      </div>

      <p class="score">Score: {{ game.score }}</p>
      <p class="progress">Progress: {{ game.currentIndex + 1 }} / {{ (countries ?? []).length }}</p>
    </div>
  </div>
</template>

<style scoped>
.sort {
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
.stim {
  margin: 10px 0;
  display: flex;
  align-items: center;
  gap: 10px;
  justify-content: center;
}
.item-name {
  font-weight: 600;
  min-width: 140px;
  text-align: right;
}
.rank {
  width: 44px;
  text-align: center;
  padding: 6px;
  border: 1px solid #e5e7eb;
  border-radius: 6px;
  font-size: 0.85rem;
}
.rank:disabled {
  background: #f3f4f6;
  cursor: not-allowed;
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
.primary:disabled {
  opacity: 0.6;
  cursor: not-allowed;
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
