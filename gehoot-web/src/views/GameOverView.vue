<script setup lang="ts">
import { useGameStore } from '../stores/game'
import { useRouter } from 'vue-router'

const game = useGameStore()
const router = useRouter()

function playAgain() {
  game.reset()
  router.push('/')
}
</script>

<template>
  <div class="gameover">
    <h1>Game over!</h1>
    <p class="score">Final score: {{ game.score }}</p>
    <p class="correct">Correct: {{ game.correctCount }} of {{ game.currentIndex }}</p>
    <div class="buttons">
      <button class="primary" @click="playAgain">Play again</button>
      <button @click="router.push('/')">Main menu</button>
    </div>
  </div>
</template>

<style scoped>
.gameover {
  text-align: center;
  padding: 40px 16px;
  max-width: 420px;
  margin: 0 auto;
}
h1 {
  font-size: 2rem;
  margin-bottom: 8px;
}
.score {
  font-size: 1.5rem;
  font-weight: 700;
  margin-bottom: 4px;
}
.correct {
  color: #6b7280;
  margin-bottom: 24px;
}
.buttons {
  display: flex;
  gap: 10px;
  justify-content: center;
}
button {
  padding: 10px 20px;
  font-size: 1rem;
  border-radius: 8px;
  cursor: pointer;
}
.primary {
  background: #2563eb;
  color: #fff;
  border: 1px solid #2563eb;
}
.primary:hover {
  background: #1d4ed8;
}
button:not(.primary) {
  background: #fff;
  border: 1px solid #e5e7eb;
  color: #1f2937;
}
button:not(.primary):hover {
  background: #f3f4f6;
}
</style>
