# 005 — Game mode UI prototype findings

**Source:** ticket `.wayfinder/tickets/005-game-mode-ui-prototype.md`
**Task:** Recommend a concrete UI/UX prototype for each game mode (Guess, Sort, Compare, Assign) for Geo Mega Quiz v1.
**Status:** HITL — human should react to this prototype before implementation begins.
**Depends on:** ticket 004 (Vue/Vite setup), ticket 002 (quiz data), ticket 003 (translations).
**Save location:** `.wayfinder/findings/` (matches notes convention established by 004).

---

## Design principles (simplicity + AI-agent friendly)

- **One shared shell** for all four modes: header, question card, answer area, feedback, navigation, progress. AI agents write one layout template and reuse it across modes.
- **Dependency-free interactions:** buttons, radio inputs, numbered rank inputs, dropdowns — no drag-and-drop library. Easy to type, easy to test with Vitest + Vue Test Utils (ticket 004 stack).
- **Type-safe:** props typed (`Question`, `Option`, `GameMode`); score/progress in a Pinia store (ticket 004).
- **Translated:** all user-facing strings come from `src/locales/{en,es,de}.json` (flat keys from ticket 003) via a `useTranslations()` composable.
- **Data-driven:** questions built from `src/data/{countries,cities}.json` (schema from ticket 002).

---

## Shared layout (all modes)

```
┌─────────────────────────────────────────────┐
│ Geo Mega Quiz   [EN ES DE]   Guess   Score │  ← header: title, language, mode, score
├─────────────────────────────────────────────┤
│  Question: Which country is this flag?      │  ← question card
│                                             │
│           [ FLAG IMAGE / TEXT ]             │  ← stimulus (image or value text)
│                                             │
│   ( ) Country A    ( ) Country B            │  ← answer options (mode-dependent)
│   ( ) Country C    ( ) Country D            │
│                                             │
│   ✓ Correct! Answer: Germany                │  ← feedback banner (after answer)
│                                             │
│  Score: 30   Progress: 2 / 10               │  ← score + progress
│  [Prev]              [Next]                 │  ← navigation
└─────────────────────────────────────────────┘
```

End-of-game overlay (replaces answer area when complete):

```
┌─────────────────────────────────────────────┐
│  Game over!                                 │
│  Final score: 30 / 100                      │
│  Correct: 3 of 10                           │
│  [Play again]      [Main menu]              │
└─────────────────────────────────────────────┘
```

**Components to create** (`src/components/game/`):
- `GameShell.vue` — header, score, progress, nav, layout wrapper (shared by all modes)
- `QuestionCard.vue` — question text + stimulus (image or text)
- `GuessOptions.vue` — 4 multiple-choice buttons (Guess mode)
- `SortRanks.vue` — numbered rank inputs 1..N per item (Sort mode)
- `CompareChoice.vue` — left/right pick buttons (Compare mode)
- `AssignMatch.vue` — item + dropdown per item (Assign mode)
- `FeedbackBanner.vue` — inline correct/wrong indicator
- `GameOver.vue` — end-of-game results overlay

**Store** (`stores/game.ts`, per ticket 004 Pinia setup): `currentQuestionIndex`, `score`, `answers[]`, `isComplete`, `setAnswer()`, `next()`.

---

## Per-mode prototypes

### 1. Guess — multiple choice
- **Stimulus:** image (flag or silhouette) or value text (population/surface/etc.).
- **Question:** "Which country is this flag?" or "Which country has a population of ~1.4B?"
- **Options:** 4 country buttons, user picks one.
- **Feedback:** selected button turns green (correct) or red (wrong); correct answer highlighted.
- **Navigation:** Next locks in the answer and advances; disabled until an option is chosen.
- **Data fit:** countries flag/silhouette → guess the country; cities population → guess the city.

### 2. Sort — ordering
- **Stimulus:** N items (default 4), each shown with name; category value hidden until reveal.
- **Question:** "Sort these countries by population (highest → lowest)."
- **Options:** each item has a numbered input `1..N` (rank); user fills all ranks.
- **Feedback:** on submit, show correct order; mark each rank ✓/✗.
- **Data fit:** countries by population/surface/max_elevation/density; cities by population/latitude/longitude.

### 3. Compare — binary choice
- **Stimulus:** two items side by side (Country A vs Country B).
- **Question:** "Which country has a larger surface area?" (or higher population, etc.)
- **Options:** two pick buttons (Left / Right).
- **Feedback:** chosen side green/red; the correct value printed under each card.
- **Data fit:** any numeric category across countries or cities.

### 4. Assign — matching
- **Stimulus:** N source items on the left (flags or cities), N targets on the right (countries).
- **Question:** "Match each flag to its country" or "Assign each city to its country."
- **Options:** each left item has a dropdown of right-side targets.
- **Feedback:** on submit, each pair marked ✓/✗; correct matches shown.
- **Data fit:** flags → countries; cities → countries.

---

## Implementation notes for AI agents

- Compose the active mode inside `GameShell` via a `mode` prop; one question component per mode.
- Score: `+10` per correct answer, stored in Pinia, shown in the header.
- Progress: `current index / total`; disable `Next` until the current question is answered.
- Translations: `useTranslations()` reads the language from the Pinia settings store and looks up flat keys in the locale JSON.
- Images: flag/silhouette SVGs referenced by filename (`flags/<id>.svg`, `silhouettes/<id>.svg`) per ticket 002; not bundled yet — render a colored placeholder box in v1 if the SVG is missing.

---

## Skipped (out of scope for v1 prototype)

- Drag-and-drop library (Sort/Assign use numbered inputs / dropdowns instead) — add when [UX testing shows it's needed].
- Animations/transitions between questions — add when [polish phase].
- Sound effects, confetti — add when [later].
- User accounts, leaderboards — out of scope for v1 (ticket 004 scope).

---

## Next step (HITL)

Human reviews this prototype. Once approved, AI agents implement the components above against the ticket 004 stack (Vue 3 + TypeScript + Vite + Pinia), using the ticket 002 data and ticket 003 locales. A rendered mockup of all four modes follows for review.
