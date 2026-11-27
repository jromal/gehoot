import { createRouter, createWebHistory, type RouteRecordRaw } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import GuessView from '../views/GuessView.vue'
import SortView from '../views/SortView.vue'
import CompareView from '../views/CompareView.vue'
import AssignView from '../views/AssignView.vue'
import GameOverView from '../views/GameOverView.vue'

const routes: RouteRecordRaw[] = [
  { path: '/', name: 'Home', component: HomeView },
  { path: '/guess', name: 'Guess', component: GuessView },
  { path: '/sort', name: 'Sort', component: SortView },
  { path: '/compare', name: 'Compare', component: CompareView },
  { path: '/assign', name: 'Assign', component: AssignView },
  { path: '/gameover', name: 'GameOver', component: GameOverView },
]

export default createRouter({
  history: createWebHistory(),
  routes,
})
