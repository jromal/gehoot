<script setup lang="ts">
import { useRoute } from 'vue-router'
import { useSettingsStore } from './stores/settings'
import { useGameStore } from './stores/game'

const route = useRoute()
const settings = useSettingsStore()
const game = useGameStore()
const settingsLanguages = ['en', 'es', 'de'] as const
</script>

<template>
  <header class="header">
    <div class="brand">Geo Mega Quiz</div>
    <div class="controls">
      <button v-for="lang in settingsLanguages" :key="lang" @click="settings.setLanguage(lang)" :class="{ active: settings.language === lang }">
        {{ lang.toUpperCase() }}
      </button>
      <span class="spacer"></span>
      <span class="mode">{{ route.name }}</span>
      <span class="score">Score: {{ game.score }}</span>
    </div>
  </header>
  <main>
    <router-view v-slot="{ Component }">
      <component :is="Component" />
    </router-view>
  </main>
</template>

<style scoped>
.header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px 16px;
  border-bottom: 1px solid #e5e7eb;
  background: #fff;
}
.brand {
  font-weight: 700;
  font-size: 1.25rem;
  letter-spacing: -0.02em;
}
.controls {
  display: flex;
  align-items: center;
  gap: 10px;
}
.controls button {
  font-size: 0.85rem;
  padding: 2px 8px;
  border: 1px solid #e5e7eb;
  border-radius: 20px;
  background: #fff;
  cursor: pointer;
}
.controls button.active {
  background: #2563eb;
  color: #fff;
  border-color: #2563eb;
}
.spacer {
  flex: 1;
}
.mode {
  font-size: 0.85rem;
  color: #6b7280;
}
.score {
  font-size: 0.85rem;
  color: #6b7280;
  font-variant-numeric: tabular-nums;
}
</style>
