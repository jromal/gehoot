<script setup lang="ts">
import { useRouter } from 'vue-router'
const router = useRouter()
</script>

<template>
  <div class="home">
    <h1>Geo Mega Quiz</h1>
    <p>Choose a game mode to start.</p>
    <button @click="router.push('/guess')">Guess</button>
    <button @click="router.push('/sort')">Sort</button>
    <button @click="router.push('/compare')">Compare</button>
    <button @click="router.push('/assign')">Assign</button>
  </div>
</template>

<style scoped>
.home {
  text-align: center;
  padding: 40px 16px;
  max-width: 420px;
  margin: 0 auto;
}
h1 {
  font-size: 2rem;
  margin-bottom: 8px;
}
p {
  color: #6b7280;
  margin-bottom: 24px;
}
button {
  display: block;
  width: 100%;
  max-width: 260px;
  margin: 8px auto;
  padding: 10px 20px;
  font-size: 1rem;
  border: 1px solid #2563eb;
  background: #2563eb;
  color: #fff;
  border-radius: 8px;
  cursor: pointer;
}
button:hover {
  background: #1d4ed8;
}
</style>
