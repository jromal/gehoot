import { defineStore } from 'pinia'

export interface Question {
  id: string
  text: string
  options: string[]
  correct: number
}

export interface GameState {
  currentIndex: number
  score: number
  answers: number[]
  correctCount: number
  submitted: boolean
  lastCorrect: boolean | null
  isComplete: boolean
}

export const useGameStore = defineStore('game', {
  state: (): GameState => ({
    currentIndex: 0,
    score: 0,
    answers: [],
    correctCount: 0,
    submitted: false,
    lastCorrect: null,
    isComplete: false,
  }),
  actions: {
    setAnswer(index: number, isCorrect: boolean) {
      if (this.submitted) return
      this.submitted = true
      this.lastCorrect = isCorrect
      this.answers.push(index)
      if (isCorrect) {
        this.score += 10
        this.correctCount++
      }
    },
    next() {
      this.currentIndex++
      this.submitted = false
      this.lastCorrect = null
    },
    complete() {
      this.isComplete = true
    },
    reset() {
      this.currentIndex = 0
      this.score = 0
      this.answers = []
      this.correctCount = 0
      this.submitted = false
      this.lastCorrect = null
      this.isComplete = false
    },
  },
})
