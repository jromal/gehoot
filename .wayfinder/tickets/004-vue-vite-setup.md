## Question

What is the recommended Vue 3 + TypeScript + Vite project setup for this quiz app?

Context: The user is a Python developer, not a web expert. All code will be written by AI coding agents. Need: project structure, Vite config, TypeScript strictness level, state management (Pinia vs Composition API provides), routing (Vue Router or single-page), CSS approach, testing setup, and linting/formatting. Recommendation should optimize for simplicity and AI-agent friendliness.

Labels: wayfinder:research

## Resolution

Recommended setup (web-first, v1):
- Build tool: Vite, scaffolded with `npm create vite@latest` (vue-ts template)
- Language: TypeScript, `strict: true` in tsconfig.json
- State management: Pinia (official; stores live outside components; `provide`/`inject` reserved for dependency injection only)
- Routing: Vue Router (lazy routes for Home / Quiz / Settings)
- CSS: scoped `<style>` in SFCs + CSS custom properties in src/styles/vars.css (no framework)
- Testing: Vitest + Vue Test Utils (tests/unit + tests/components)
- Lint/format: ESLint flat config + eslint-plugin-vue + Prettier, format-on-save

Project layout: flat `src/` (main.ts, App.vue, router/, stores/, views/, components/, composables/, locales/, types/, assets/, styles/) plus `tests/`.

Full findings with per-topic rationale and primary-source citations:
- Branch: research/004-vue-vite-setup (commit c546300)
- Findings file: .wayfinder/findings/004-vue-vite-setup-findings.md
- Browse branch: https://github.com/javier-romera/gehoot/tree/research/004-vue-vite-setup

Status: resolved

**Implementation (this session):**
- package.json, vite.config.ts, tsconfig.json (strict mode, @/* path alias), index.html created
- src/main.ts, App.vue, router/index.ts (4 routes: dataset → category → mode → quiz)
- src/stores/quiz.ts (Pinia: dataset, category, mode, score, progress)
- src/styles/vars.css (CSS custom properties + base component styles)
- src/types/data.ts, src/data/categories.ts (category config)
- src/views/SelectDatasetView.vue, SelectCategoryView.vue, SelectModeView.vue, QuizView.vue
- src/locales/en.json, es.json, de.json (44 keys each, from ticket 003)
- src/data/countries.json (15 countries), cities.json (10 cities), config.json (from ticket 002)
- public/flags/*.png, public/silhouettes/*.png (extracted from legacy CSV data)
- .eslintrc.cjs, .prettierrc, .gitignore, vite-env.d.ts
- Build: `npm run build` passes. Sort drag-and-drop not yet implemented (follow-up).
