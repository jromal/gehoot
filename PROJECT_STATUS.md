# GEHOOT QUIZ APP - PROJECT STATUS

**Date:** 2026-11-27  
**Repo:** `C:\Users\romera\OneDrive - Henkel\Python_in_OneDrive\_my_old_code_\gehoot`  
**Branch:** `feature/003-translation-files` (commit `278e315`)  
**Remote:** `https://github.com/javier-romera/gehoot.git` (moved to `https://github.com/jromal/gehoot.git`)

---

## WHAT THIS IS

Geo Mega Quiz (gehoot) — modernized from an outdated Kivy/KivyMD Python 3.8 Android-only app (v0.74.4) into a modern cross-platform web application.

**Stack:** Vue 3 + TypeScript + Vite + Pinia + Vue Router  
**Build tool:** Vite  
**State:** Pinia  
**Routing:** Vue Router (4 screens)  
**Styling:** CSS custom properties + scoped SFC styles  
**Lint/format:** ESLint + Prettier  
**Tests:** Vitest

---

## HOW TO RUN

**Prerequisites:** Node.js LTS installed on the machine.

```bash
cd C:\Users\romera\OneDrive - Henkel\Python_in_OneDrive\_my_old_code_\gehoot
```

**Build for production:**
```bash
npm run build
```
Output goes to `dist/`.

**Run dev server (hot reload):**
```bash
npm run dev
```
App opens at `http://localhost:5173`.

**One-click build + dev server:** Double-click `test.cmd` in the repo root.

---

## PROJECT STRUCTURE

```
gehoot/
├── .wayfinder/                 # Wayfinder planning map & tickets
│   ├── map.md                  # Destination, decisions, frontier
│   ├── tickets/                # Individual decision tickets (001-006)
│   └── findings/               # Research subagent findings
├── public/                     # Static assets (served at /)
│   ├── flags/*.png             # 277 flag PNGs (from photos/flags/w320/)
│   └── silhouettes/*.png       # 105 silhouette PNGs (from photos/silhouettes/)
├── src/
│   ├── main.ts                 # App entry (Pinia + Router + mount)
│   ├── App.vue                 # Shell: header + Cancel + router-view
│   ├── styles/vars.css         # CSS variables + base component styles
│   ├── router/index.ts         # 4 routes (dataset → category → mode → quiz)
│   ├── stores/
│   │   ├── quiz.ts             # Game state (dataset, category, mode, score)
│   │   └── lang.ts             # Language state (en/es/de)
│   ├── views/
│   │   ├── SelectDatasetView.vue   # Pick countries/cities
│   │   ├── SelectCategoryView.vue  # Pick category (flag/silhouette/population/etc.)
│   │   ├── SelectModeView.vue      # Pick game mode (assign/guess/sort/compare)
│   │   └── QuizView.vue            # Game screen: question, options, feedback, results
│   ├── data/
│   │   ├── countries.json      # 195 countries (name, flag, silhouette, stats)
│   │   ├── cities.json         # 245 cities (name, population, lat, lon)
│   │   ├── config.json         # Dataset/category config
│   │   └── categories.ts       # Category metadata (types, units, modes)
│   ├── types/
│   │   └── data.ts             # TypeScript interfaces
│   └── vite-env.d.ts           # Vite + JSON module declarations
├── src/locales/
│   ├── en.json                 # English translations (44 keys)
│   ├── es.json                 # Spanish translations (44 keys)
│   └── de.json                 # German translations (44 keys)
├── package.json                # Dependencies & scripts
├── vite.config.ts              # Vite config (@/ alias, port 5173)
├── tsconfig.json               # TypeScript strict mode
├── .eslintrc.cjs               # ESLint config
├── .prettierrc                 # Prettier config
├── .gitignore                  # Ignores node_modules/, dist/, photos/
├── test.cmd                    # Double-click: build + start dev server
├── generate_countries.cjs      # Script: build countries.json from legacy CSV
├── generate_cities.cjs         # Script: build cities.json from legacy CSV
├── extract_flags.js            # Script: extract flag PNGs from photos/flags/w320/
├── extract_silhouettes.js      # Script: extract silhouette PNGs from photos/silhouettes/
└── legacy/                     # Original Kivy app (archived, not used)
```

---

## GAME FLOW

1. **Select dataset** — Countries or Cities
2. **Select category** — Flag, Silhouette, Population, Surface, Max Elevation, Density, Latitude, Longitude (filtered by dataset)
3. **Select game mode** — Assign (value → name), Guess (name → value), Sort (drag into order), Compare (A vs B)
4. **Play** — Question, stimulus (image or text), 4 options (2×2 grid), Submit → Correct/Wrong feedback + correct answer revealed → Continue → Next question → Game Over results

**Language selector** in header (EN/ES/DE) — applies to country/city names throughout.

---

## WAYFINDER TICKETS (ALL RESOLVED)

| Ticket | Title | Type | Status |
|--------|-------|------|--------|
| 001 | Host static JSON data | Research | Resolved — GitHub Pages (same repo) |
| 002 | Curate quiz data | Task | Resolved — 195 countries, 245 cities |
| 003 | Translation files | Task | Resolved — EN/ES/DE, 44 keys each |
| 004 | Vue/Vite project setup | Research | Resolved — scaffold implemented |
| 005 | Game mode UI prototype | Prototype (HITL) | Resolved — `.wayfinder/prototype/quiz-prototype.html` |
| 006 | Tauri desktop wrapping | Research | Resolved — Tauri v2 documented |

See `.wayfinder/map.md` for the full map and ticket links.

---

## KNOWN GAPS / NEXT STEPS

1. **Sort mode drag-and-drop** — Rendering exists in `QuizView.vue`; drag-and-drop handlers (`onDragStart`, `onDrop`) are implemented but may need testing.
2. **Countries without silhouette images** — 103/195 have silhouettes; the rest will show a broken image. Add more silhouette PNGs to `public/silhouettes/` or handle missing gracefully.
3. **Unit tests** — Vitest is configured but no tests written yet (`tests/` directory empty).
4. **Tauri desktop** — Research done (ticket 006); not implemented. See `.wayfinder/tickets/006-tauri-desktop.md`.
5. **Mobile (Capacitor)** — Not started. See fog in `.wayfinder/map.md`.

---

## IMPORTANT FILES FOR CONTINUING

- `test.cmd` — one-click build + dev server
- `package.json` — dependencies (`vue`, `vue-router`, `pinia`, `vite`, `typescript`, `vitest`, `eslint`, `prettier`)
- `src/views/QuizView.vue` — the main game screen (core logic)
- `src/stores/quiz.ts` — game state
- `src/stores/lang.ts` — language state
- `src/data/countries.json` / `src/data/cities.json` — quiz data
- `src/locales/en.json` / `es.json` / `de.json` — translations
- `.wayfinder/map.md` — wayfinder map with all decisions and frontier

---

## GIT

- **Branch:** `feature/003-translation-files`
- **Last commit:** `278e315` — "feat: modernize geehoot to Vue 3 + TypeScript web app"
- **Remote:** `gehoot` → `https://github.com/javier-romera/gehoot.git` (moved to `https://github.com/jromal/gehoot.git`)
- **To push:** `git push https://github.com/jromal/gehoot.git feature/003-translation-files`
- `.gitignore` ignores: `node_modules/`, `dist/`, `photos/`

---

## NOTES

- The old Kivy codebase is preserved under `legacy/` (not used by the new app).
- The `photos/` folder contains the original flag/silhouette source images; processed PNGs are in `public/flags/` and `public/silhouettes/`.
- `photos/` is in `.gitignore` (too large); processed assets are committed to `public/`.
- `node_modules/` and `dist/` are in `.gitignore` (not committed).
