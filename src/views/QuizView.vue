<template>
  <div class="screen active">
    <div class="progress">
      <div class="progress-fill" :style="{ width: progress + '%' }"></div>
    </div>

    <div id="q-container" style="margin-bottom:1rem">
      <h3>Question {{ qi + 1 }} / {{ total }}</h3>
      <p v-if="questionText" style="margin-top:0.5rem">{{ questionText }}</p>
      <p v-if="datasetCat" class="meta" style="margin-top:0.5rem">
        Dataset: {{ dataset }} · Category: {{ datasetCat }}
      </p>
    </div>

    <div v-if="stimulusShown" class="stimulus">
      <img v-if="catKey === 'flag'" class="flag-img" :src="stimulusSrc" alt="flag" @error="stimulusSrc='/flags/placeholder.png'" />
      <div v-else-if="catKey === 'silhouette'" class="flag-img" :style="{ backgroundImage: `url(${stimulusSrc})` }"></div>
      <div v-else class="text-val">{{ stimulusVal }}</div>
      <div v-if="stimulusUnit" class="unit">{{ stimulusUnit }}</div>
    </div>

    <div v-if="mode === 'sort'" class="sort-list">
      <div
        v-for="(sortIdx, i) in sortOrder"
        :key="i"
        class="sort-item"
        :draggable="true"
        @dragstart="onDragStart(i)"
        @dragover.prevent
        @drop="onDrop(i)"
      >
        <span class="drag-handle">⠿</span>
        {{ sortItems[sortIdx].name }}
      </div>
    </div>
    <div v-else class="options">
      <div
        v-for="(opt, i) in options"
        :key="i"
        class="option"
        :class="{ selected: selectedIdx === i, correct: correctIdx === i && answered, wrong: selectedIdx === i && selectedIdx !== correctIdx && answered }"
        @click="selectOption(i)"
      >
        <img v-if="optType === 'image'" class="flag-img" :src="opt.value" alt="option" @error="opt.value='/flags/placeholder.png'" />
        <span v-else>{{ opt.label }}</span>
      </div>
    </div>

    <div v-if="feedback" class="feedback" :class="{ correct: answered && selectedIdx === correctIdx, wrong: answered && selectedIdx !== correctIdx && selectedIdx !== null }">
      {{ feedback }}
    </div>

    <div v-if="revealShown" class="reveal-answer">
      <span class="label">{{ revealLabel }}:</span>
      <span class="value">{{ revealValue }}</span>
    </div>

    <div id="nav" style="margin-top:1rem; display:flex; gap:0.5rem;">
      <button
        v-if="!answered && selectedIdx !== null"
        class="btn"
        @click="submitAnswer"
      >
        Submit
      </button>
      <button
        v-else-if="answered && !isLast"
        class="btn"
        @click="continueToNext"
      >
        Continue
      </button>
      <button
        v-else-if="answered && isLast"
        class="btn"
        @click="showResult"
      >
        Finish
      </button>
    </div>

    <div v-if="showResultView" class="result">
      <h2>Game Over</h2>
      <div class="score">{{ score }} / {{ total }}</div>
      <p>{{ resultMsg }}</p>
      <button class="btn" @click="$router.push('/select/dataset')">Play Again</button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { useQuizStore } from '@/stores/quiz'
import { useLangStore } from '@/stores/lang'
import countries from '@/data/countries.json'
import cities from '@/data/cities.json'

const route = useRoute()
const store = useQuizStore()
const langStore = useLangStore()

const dataset = route.params.dataset as string
const categoryKey = route.params.category as string
const mode = route.params.mode as 'assign' | 'guess' | 'sort' | 'compare'

const allItems: any[] = dataset === 'countries' ? countries : cities
const total = mode === 'sort' || mode === 'compare' ? 6 : allItems.length

const qi = ref(0)
const score = ref(0)
const selectedIdx = ref<number | null>(null)
const correctIdx = ref<number | null>(null)
const answered = ref(false)
const showResultView = ref(false)
const feedback = ref('')
const revealShown = ref(false)
const revealLabel = ref('')
const revealValue = ref('')

let currentCorrectValue: any = null
let sortItems: any[] = []
let draggedIndex: number | null = null
const sortOrder = ref<number[]>([])

const CATS_COUNTRIES = [
  { key: 'flag', label: 'Flag', type: 'image', modes: ['assign', 'guess'] },
  { key: 'silhouette', label: 'Silhouette', type: 'image', modes: ['assign', 'guess'] },
  { key: 'population', label: 'Population', type: 'number', unit: 'M', modes: ['assign', 'guess', 'sort', 'compare'] },
  { key: 'surface', label: 'Surface', type: 'number', unit: 'km²', modes: ['assign', 'guess', 'sort', 'compare'] },
  { key: 'max_elevation', label: 'Max. Elevation', type: 'number', unit: 'm', modes: ['assign', 'guess', 'sort', 'compare'] },
  { key: 'density', label: 'Density', type: 'number', unit: '/km²', modes: ['assign', 'guess', 'sort', 'compare'] }
]
const CATS_CITIES = [
  { key: 'population', label: 'Population', type: 'number', unit: 'M', modes: ['assign', 'guess', 'sort', 'compare'] },
  { key: 'latitude', label: 'Latitude', type: 'number', unit: '°', modes: ['assign', 'guess', 'sort', 'compare'] },
  { key: 'longitude', label: 'Longitude', type: 'number', unit: '°', modes: ['assign', 'guess', 'sort', 'compare'] }
]

const allCats = dataset === 'countries' ? CATS_COUNTRIES : CATS_CITIES
const category = allCats.find((c: any) => c.key === categoryKey)!
const catKey = category.key

const progress = computed(() => mode === 'sort' || mode === 'compare' ? 0 : (qi.value / total) * 100)
const isLast = computed(() => qi.value + 1 >= total)

const questionText = computed(() => {
  if (mode === 'assign') return 'Which country/city is this?'
  if (mode === 'guess') return `What is the ${category.label} of ${getName(currentItem.value)}?`
  if (mode === 'sort') return `Sort by ${category.label} (largest first)`
  if (mode === 'compare') {
    const catLabel = catKey === 'latitude' ? 'more north' : catKey === 'longitude' ? 'more east (Map centered on Europe)' : `bigger ${category.label}`
    return `Which is ${catLabel}?`
  }
  return ''
})

const currentItem = computed(() => allItems[qi.value])
const datasetCat = computed(() => category.label)

const getName = (item: any) => {
  if (langStore.lang === 'es' && item.name_es) return item.name_es
  if (langStore.lang === 'de' && item.name_de) return item.name_de
  return item.name
}

const stimulusShown = ref(false)
const stimulusType = ref<'image' | 'number' | null>(null)
const stimulusSrc = ref('')
const stimulusVal = ref('')
const stimulusUnit = ref('')

const formatVal = (v: any, cat: any) => {
  if (cat.type === 'number') {
    if (cat.key === 'surface' || cat.key === 'max_elevation') return v.toLocaleString()
    return v
  }
  return v
}

const showStimulus = () => {
  stimulusShown.value = true
  if (category.type === 'image') {
    stimulusType.value = 'image'
    if (catKey === 'flag') {
      stimulusSrc.value = `/flags/${currentItem.value.id.toLowerCase()}.png`
      stimulusVal.value = ''
      stimulusUnit.value = ''
    } else {
      stimulusSrc.value = `/silhouettes/${currentItem.value.id.toLowerCase()}.png`
      stimulusVal.value = ''
      stimulusUnit.value = ''
    }
  } else {
    stimulusType.value = 'number'
    stimulusSrc.value = ''
    stimulusVal.value = formatVal(currentItem.value[catKey], category)
    stimulusUnit.value = category.unit || ''
  }
}

const options = ref<any[]>([])
const optType = ref<'image' | 'text'>('text')

const pickOptions = (arr: any[], correct: any, n: number) => {
  const others = arr.filter((x: any) => x !== correct)
  const shuffled = [...others].sort(() => Math.random() - 0.5).slice(0, n - 1)
  return [correct, ...shuffled].sort(() => Math.random() - 0.5)
}

const nextQuestion = () => {
  if (qi.value >= total) { showResultView.value = true; return }
  answered.value = false
  selectedIdx.value = null
  correctIdx.value = null
  revealShown.value = false
  feedback.value = ''
  options.value = []
  stimulusShown.value = false

  if (mode === 'assign') {
    showStimulus()
    const optsList = pickOptions(allItems.map((x: any) => getName(x)), getName(currentItem.value), 4)
    correctIdx.value = optsList.indexOf(getName(currentItem.value))
    currentCorrectValue = getName(currentItem.value)
    options.value = optsList.map((name: string) => ({ label: name, value: name }))
    optType.value = 'text'
  } else if (mode === 'guess') {
    stimulusShown.value = false
    const uniqueVals = [...new Set(allItems.map((x: any) => x[catKey]))]
    const optsList = pickOptions(uniqueVals, currentItem.value[catKey], 4)
    correctIdx.value = optsList.indexOf(currentItem.value[catKey])
    currentCorrectValue = getName(currentItem.value)
    if (category.type === 'image') {
      const imgOpts = allItems.map((x: any) => ({ label: getName(x), value: category.key === 'flag' ? `/flags/${x.id.toLowerCase()}.png` : `/silhouettes/${x.id.toLowerCase()}.png`, id: x.id }))
      const correctObj = imgOpts.find((x: any) => x.id === currentItem.value.id)!
      const others = imgOpts.filter((x: any) => x.id !== currentItem.value.id).sort(() => Math.random() - 0.5).slice(0, 3)
      const all = [correctObj, ...others].sort(() => Math.random() - 0.5)
      correctIdx.value = all.findIndex((x: any) => x.id === currentItem.value.id)
      options.value = all
      optType.value = 'image'
    } else {
      const uniqueVals = [...new Set(allItems.map((x: any) => x[catKey]))]
      const optsList = pickOptions(uniqueVals, currentItem.value[catKey], 4)
      options.value = optsList.map((val: any) => ({ label: formatVal(val, category), value: val }))
      optType.value = 'text'
    }
  } else if (mode === 'sort') {
    sortItems = [...allItems].sort(() => Math.random() - 0.5).slice(0, 4)
    options.value = sortItems.map((it: any) => ({ label: getName(it), value: getName(it), id: it.id }))
    sortOrder.value = sortItems.map((_, i) => i)
    optType.value = 'text'
  } else if (mode === 'compare') {
    let b = allItems[Math.floor(Math.random() * allItems.length)]
    while (b === currentItem.value) b = allItems[Math.floor(Math.random() * allItems.length)]
    options.value = [currentItem.value, b].map((it: any) => ({ label: getName(it), value: getName(it), id: it.id }))
    optType.value = 'text'
  }
}

const selectOption = (idx: number) => {
  selectedIdx.value = idx
}

const onDragStart = (index: number) => {
  draggedIndex = index
}

const onDrop = (targetIndex: number) => {
  if (draggedIndex === null || draggedIndex === targetIndex) return
  const newOrder = [...sortOrder.value]
  const [moved] = newOrder.splice(draggedIndex, 1)
  newOrder.splice(targetIndex, 0, moved)
  sortOrder.value = newOrder
  draggedIndex = null
}

const submitAnswer = () => {
  if (mode === 'sort') {
    const isCorrect = sortOrder.value.every((idx, i) => {
      const item = sortItems[idx]
      const correctItem = [...sortItems].sort((a: any, b: any) => b[catKey] - a[catKey])[i]
      return item.id === correctItem.id
    })
    if (isCorrect) { score.value++; feedback.value = 'Correct!' }
    else { feedback.value = 'Wrong.' }
    answered.value = true
    revealShown.value = true
    const correct = [...sortItems].sort((a: any, b: any) => b[catKey] - a[catKey]).map((x: any) => getName(x))
    revealLabel.value = 'Correct order'
    revealValue.value = correct.join(' → ')
    return
  }

  if (selectedIdx.value === null) return
  const isCorrect = selectedIdx.value === correctIdx.value
  if (isCorrect) { score.value++; feedback.value = 'Correct!' }
  else { feedback.value = 'Wrong.' }
  answered.value = true
  revealShown.value = true

  if (category.type === 'image') {
    revealLabel.value = 'Correct answer'
    revealValue.value = currentCorrectValue
  } else if (mode === 'assign') {
    revealLabel.value = 'Correct answer'
    revealValue.value = currentCorrectValue
  } else if (mode === 'compare') {
    const cards = options.value
    const valA = cards[0].value === getName(currentItem.value) ? currentItem.value[catKey] : allItems.find((x: any) => getName(x) === cards[0].value)?.[catKey]
    const valB = cards[1].value === getName(currentItem.value) ? currentItem.value[catKey] : allItems.find((x: any) => getName(x) === cards[1].value)?.[catKey]
    const correctName = valA >= valB ? cards[0].label : cards[1].label
    revealLabel.value = `Bigger ${category.label}`
    revealValue.value = correctName
  }
}

const continueToNext = () => {
  selectedIdx.value = null
  qi.value++
  nextQuestion()
}

const showResult = () => {
  showResultView.value = true
}

const resultMsg = computed(() => {
  if (score.value === total) return 'Perfect!'
  if (score.value >= total / 2) return 'Good!'
  return 'Practice more!'
})

onMounted(() => {
  store.startGame(dataset, category as any, mode)
  nextQuestion()
})
</script>

<style scoped>
.meta {
  font-size: 0.85rem;
  color: #94a3b8;
}
.stimulus {
  border: 1px solid #334155;
  border-radius: 0.75rem;
  padding: 1rem;
  margin-bottom: 1rem;
  background: #1e293b;
  text-align: center;
}
.flag-img {
  width: 120px;
  height: 80px;
  object-fit: contain;
  border: 1px solid #334155;
  border-radius: 0.5rem;
}
.sil-img {
  width: 120px;
  height: 80px;
  object-fit: contain;
  border: 1px solid #334155;
  border-radius: 0.5rem;
}
.text-val {
  font-size: 2rem;
  font-weight: 700;
  color: #38bdf8;
}
.unit {
  font-size: 1rem;
  color: #94a3b8;
  margin-left: 0.25rem;
}
.sort-item {
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 0.5rem;
  padding: 0.75rem 1rem;
  margin-bottom: 0.5rem;
  cursor: grab;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}
.sort-item:active {
  cursor: grabbing;
}
.sort-item.dragging {
  opacity: 0.5;
}
.drag-handle {
  color: #64748b;
  font-size: 1.25rem;
}
.result {
  text-align: center;
  padding: 2rem;
}
.score {
  font-size: 3rem;
  font-weight: 800;
  color: #38bdf8;
}
</style>
