<template>
  <div class="screen active">
    <h2>Select dataset</h2>
    <div class="selection-grid">
      <div class="card" @click="router.push('/select/category/countries')">
        <h3>Countries</h3>
        <p>Flag · Silhouette · Population · Surface · Max Elevation · Density</p>
      </div>
      <div class="card" @click="router.push('/select/category/cities')">
        <h3>Cities</h3>
        <p>Population · Latitude · Longitude</p>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { useRouter } from 'vue-router'
const router = useRouter()
</script>

<style scoped>
.selection-grid {
  max-width: 420px;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: 1rem;
}
.card {
  margin-bottom: 0;
}
</style>
