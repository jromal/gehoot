## Question

What should the UI/UX look like for each game mode (Guess, Sort, Compare, Assign)?

Context: Game modes are being redesigned from scratch. Need a concrete prototype (wireframe/mockup or stub UI) for each mode showing: question display, answer options, feedback (correct/wrong), score/progress, navigation between questions, and end-of-game results. This is a HITL ticket — the human should react to the prototype before implementation begins.

Labels: wayfinder:prototype

## Asset

Prototype: `.wayfinder/prototype/quiz-prototype.html` — single HTML file, open in any browser, no tooling needed.

**Flow:** Dataset (Countries/Cities) → Category → Game mode (3 selection screens).

**Mode matrix:**

| Mode | Stimulus during question | Options | After answer |
|------|-------------------------|---------|--------------|
| **Assign** | Value — flag image OR number value (stimulus shown) | Country/city names (2×2 grid) | Correct name green, your pick red, correct value revealed |
| **Guess** | Country/city name in question text only (NO stimulus, NO value) | Number values OR flag/silhouette images (2×2 grid) | Correct value green, your pick red, correct value revealed |
| **Sort** | Names only (no values/units) | Drag 4 items into order (largest first) | Correct order revealed after submit |
| **Compare** | Two place names A vs B (no values) | Pick which has bigger value (full width cards) | Correct card green, your pick red, bigger value revealed |

**Stimulus per category:** flag → image (`src/data/flags/<id>.png`); silhouette → image (`src/data/silhouettes/<id>.png`); population/surface/max_elevation/density/latitude/longitude → text value+unit.

**Image options:** flag options show flag image + name; silhouette options show silhouette image only (no name) per user feedback.

**Dataset/category on all screens:** each quiz screen shows "Dataset: X · Category: Y" below the question text.

**Image assets:** 6 flag PNGs + 6 silhouette PNGs extracted from legacy `data_flags.csv` / `data_silhouettes.csv` into `src/data/flags/` and `src/data/silhouettes/`.

**Screens:**
- App shell: header + user + Cancel button (always visible, with confirmation dialog)
- Select dataset (Countries/Cities) — cards show category names
- Select category (filtered by dataset, 2 tiles per line, name only)
- Select game mode (filtered by category, 2 tiles per line)
- Assign screen: image/text stimulus → 4 name options
- Guess screen: name question → 4 value options (no value shown during question; value shown after answer)
- Sort screen: drag-and-drop list of 4 names → Submit order
- Compare screen: A vs B full-width name cards → pick one
- End-of-game results: score, message, Play Again

**Navigation fixes:**
- Submit button appears after selecting an option
- Continue button appears after answering (Finish on last question)
- Scroll to button after feedback (`scrollIntoView`)
- Both user's pick and correct answer highlighted after feedback
- Cancel button in header (always visible) with confirmation dialog
- Game over hidden during active game

**Known remaining items:**
- Silhouette images: placeholder only; real silhouette PNGs needed from old game data
- Actual quiz data: 15 countries + 10 cities to be loaded from `src/data/` JSON files

## Resolution — resolved

**Prototype:** `.wayfinder/prototype/quiz-prototype.html` — single HTML file, open in any browser, no tooling needed.

**Final mode matrix:**

| Mode | Stimulus during question | Options | After answer |
|------|-------------------------|---------|--------------|
| Assign | Value — flag image OR number value (stimulus shown) | Country/city names | Correct name green, your pick red, correct value revealed |
| Guess | Country/city name in question text only (NO stimulus, NO value) | Number values OR flag/silhouette images | Correct value green, your pick red, correct value revealed |
| Sort | Names only (no values/units) | Drag 4 items into order (largest first) | Correct order revealed after submit |
| Compare | Two place names A vs B (no values) | Pick which has bigger value (full width cards) | Correct card green, your pick red, bigger value revealed |

**Flow:** Dataset → Category → Game mode (3 selection screens, 2 tiles per line except cities=1 per row).

**Image assets:** 6 flag PNGs + 6 silhouette PNGs extracted from legacy CSVs into `src/data/flags/` and `src/data/silhouettes/`.

**Navigation:** Submit after selecting → Continue after answering (Finish on last) → Cancel with confirmation dialog (always visible in header).

**Known follow-ups (minor, to fix during implementation):**
- Real silhouette PNGs extracted but may need visual tuning
- Quiz data to be loaded from `src/data/countries.json` and `src/data/cities.json` (created in ticket 002)
- Translation files in `src/locales/` (created in ticket 003)
