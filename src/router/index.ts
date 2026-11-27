import { createRouter, createWebHistory, type RouteRecordRaw } from 'vue-router'

const routes: RouteRecordRaw[] = [
  { path: '/', redirect: '/select/dataset' },
  { path: '/select/dataset', name: 'SelectDataset', component: () => import('@/views/SelectDatasetView.vue') },
  { path: '/select/category/:dataset', name: 'SelectCategory', component: () => import('@/views/SelectCategoryView.vue') },
  { path: '/select/mode/:dataset/:category', name: 'SelectMode', component: () => import('@/views/SelectModeView.vue') },
  { path: '/quiz/:dataset/:category/:mode', name: 'Quiz', component: () => import('@/views/QuizView.vue') }
]

export default createRouter({
  history: createWebHistory(import.meta.env.BASE_URL || '/'),
  routes
})
