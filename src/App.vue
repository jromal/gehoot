<template>
  <header>
    <div class="title">Geo Mega Quiz</div>
    <div class="user">Guest</div>
    <select v-model="langStore.lang" class="lang-select">
      <option v-for="l in langStore.available" :key="l" :value="l">{{ l.toUpperCase() }}</option>
    </select>
    <button class="btn secondary" @click="cancelGame">Cancel</button>
  </header>

  <router-view v-slot="{ Component }">
    <transition name="fade" mode="out-in">
      <component :is="Component" />
    </transition>
  </router-view>
</template>

<script setup lang="ts">
import { useQuizStore } from '@/stores/quiz'
import { useLangStore } from '@/stores/lang'
const store = useQuizStore()
const langStore = useLangStore()

const cancelGame = () => {
  if (confirm('Cancel the current game? All progress will be lost.')) {
    store.resetGame()
  }
}
</script>

<style scoped>
header {
  background: #1e293b;
  padding: 1rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid #334155;
}
.title {
  font-size: 1.25rem;
  font-weight: 700;
  color: #38bdf8;
}
.user {
  color: #e2e8f0;
}
.fade-enter-active, .fade-leave-active {
  transition: opacity 0.2s ease;
}
.fade-enter-from, .fade-leave-to {
  opacity: 0;
}
.lang-select {
  background: #334155;
  color: #e2e8f0;
  border: 1px solid #475569;
  border-radius: 0.375rem;
  padding: 0.25rem 0.5rem;
  font-size: 0.875rem;
  margin-right: 0.5rem;
}
</style>
