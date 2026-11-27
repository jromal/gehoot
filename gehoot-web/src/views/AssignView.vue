<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import { useGameStore } from '../stores/game'
import { useSettingsStore } from '../stores/settings'
import { useTranslations } from '../composables/useTranslations'
import { useQuizData } from '../composables/useQuizData'
import { useRouter } from 'vue-router'
import type { City } from '../types/city'

const game = useGameStore()
const settings = useSettingsStore()
const t = useTranslations(settings.language)
const router = useRouter()
watch(() => settings.language, (lang) => t.setLanguage(lang))

const { data: cities, loading, error } = useQuizData<City>('/data/cities.json')

const items = computed(() => cities.value?.slice(0, 4) ?? [])
const targets = computed(() => [...new Set(items.value.map((c: City) => c.country))])
const selections = ref<Record<string, string>>({})

const allMatched = computed(() =>
  items.value.every((c: City) => selections.value[c.name] === c.country)
)

function submit() {
  if (game.submitted) return
  game.setAnswer(0, allMatched.value)
}

function handleNext() {
  game.next()
  selections.value = {}
  if (game.currentIndex >= (cities.value?.length ?? 0)) {
    router.push('/gameover')
  }
}
</script>

<template>
  <div class="assign">
    <div v-if="loading">Loading…</div>
    <div v-else-if="error">{{ error }}</div>
    <div v-else>
      <h2>{{ t.t('assign') }}</h2>
      <p>{{ t.t('cities') }} → {{ t.t('countries') }}</p>

      <div v-if="game.submitted" class="feedback" :class="game.lastCorrect ? 'correct' : 'wrong'">
        {{ game.lastCorrect ? t.t('yes') : t.t('no') }}! All matches correct: {{ game.lastCorrect ? 'yes' : 'no' }}.
      </div>

      <div class="pairs">
        <div class="pair" v-for="item in items" :key="item.id">
          <div class="item-name">{{ item.name }}</div>
          <select
            class="target"
            v-model="selections[item.name]"
            :disabled="game.submitted || loading"
          >
            <option value="">Select…</option>
            <option v-for="target in targets" :key="target" :value="target">{{ target }}</option>
          </select>
        </div>
      </div>

      <div v-if="!game.submitted" class="nav">
        <button class="primary" @click="submit" :disabled="!allMatched">{{ t.t('submit') }}</button>
      </div>
      <div v-if="game.submitted" class="nav">
        <button class="primary" @click="handleNext">{{ t.t('next') }}</button>
      </div>

      <p class="score">Score: {{ game.score }}</p>
      <p class="progress">Progress: {{ game.currentIndex + 1 }} / {{ (cities ?? []).length }}</p>
    </div>
  </div>
</template>

<style scoped>
.assign {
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
.pairs {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-bottom: 16px;
}
.pair {
  display: flex;
  align-items: center;
  gap: 10px;
  justify-content: center;
}
.item-name {
  font-weight: 600;
  min-width: 130px;
  text-align: right;
}
.target {
  width: 150px;
  padding: 6px;
  border: 1px solid #e5e7eb;
  border-radius: 6px;
  font-size: 0.85rem;
  background: #fff;
}
.target:disabled {
  background: #f3f4f6;
  cursor: not-allowed;
}
.nav {
  margin-top: 16px;
}
.primary {
  padding: 10px 20px;
  border: 1px solid #2563eb;
  background: #2563eb;
  color: #fff;
  border-radius: 8px;
  cursor: pointer;
  font-size: 1rem;
}
.primary:disabled {
  opacity: 0.5;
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
