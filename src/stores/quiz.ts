import { defineStore } from 'pinia'

export interface QuizItem {
  id: string
  name: string
  country?: string
  flag?: string
  population?: number
  surface?: number
  max_elevation?: number
  density?: number
  latitude?: number
  longitude?: number
}

export interface QuizCategory {
  key: string
  label: string
  type: 'image' | 'number'
  unit?: string
  modes: ('assign' | 'guess' | 'sort' | 'compare')[]
}

export interface QuizDataset {
  key: string
  label: string
  categories: QuizCategory[]
}

export interface GameState {
  dataset: string | null
  category: QuizCategory | null
  mode: 'assign' | 'guess' | 'sort' | 'compare' | null
  currentQuestionIndex: number
  score: number
  selectedIdx: number | null
}

export const useQuizStore = defineStore('quiz', {
  state: (): GameState => ({
    dataset: null,
    category: null,
    mode: null,
    currentQuestionIndex: 0,
    score: 0,
    selectedIdx: null
  }),
  getters: {
    isGameActive: (state) => state.dataset !== null && state.category !== null && state.mode !== null,
    progressPercent: (state) => {
      if (!state.category || state.mode === 'sort' || state.mode === 'compare') return 0
      return 0 // computed per mode
    }
  },
  actions: {
    startGame(dataset: string, category: QuizCategory, mode: 'assign' | 'guess' | 'sort' | 'compare') {
      this.dataset = dataset
      this.category = category
      this.mode = mode
      this.currentQuestionIndex = 0
      this.score = 0
      this.selectedIdx = null
    },
    nextQuestion() {
      this.currentQuestionIndex++
      this.selectedIdx = null
    },
    resetGame() {
      this.dataset = null
      this.category = null
      this.mode = null
      this.currentQuestionIndex = 0
      this.score = 0
      this.selectedIdx = null
    }
  }
})
