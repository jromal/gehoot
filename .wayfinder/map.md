## Destination

Modernize Geo Mega Quiz (gehoot) from an outdated Kivy/KivyMD Android-only app into a modern cross-platform quiz application, starting as a pure web app (Vue 3 + TypeScript + Vite) targeting web first, then desktop via Tauri, with fresh curated JSON data, hybrid offline/online data model, EN+ES+DE+ extensible translations, redesigned game modes (all of them), and local-first with accounts later.

## Notes

- Original app: Python 3.8, Kivy 2.0.0, KivyMD, buildozer, Android-only, v0.74.4
- User background: Python, not a web expert
- All code will be written by AI coding agents → prefer simple, well-documented, type-safe stacks
- Phased: web + desktop first, mobile (Android/iOS) later

## Decisions so far

- [001 Host static JSON data](tickets/001-host-json-data.md): GitHub Pages (same repo), fetch from `https://<user>.github.io/<repo>/data/<file>.json`. Zero new accounts, `git push` updates, HTTPS automatic. Research branch: `research/001-host-json-data`.
- [002 Curate quiz data](tickets/002-curate-quiz-data.md): 15 countries + 10 cities curated in `src/data/countries.json` and `src/data/cities.json`, config in `src/data/config.json`. Schema: `{ id, name, data: { category: value } }`; flag/silhouette as image file references. Research/task branch: `feature/002-curate-quiz-data`.
- [003 Translation files](tickets/003-translation-files.md): `src/locales/en.json`, `src/locales/es.json`, `src/locales/de.json` — 44 flat key-value translation keys each, identical key sets. Branch: `feature/003-translation-files`.
- [004 Vue/Vite project setup](tickets/004-vue-vite-setup.md): Vue 3 + TypeScript (`strict`) + Vite + Pinia + Vue Router + scoped SFC CSS + CSS custom properties + Vitest + ESLint + Prettier, scaffolded via `npm create vue@latest`. Research branch: `research/004-vue-vite-setup`.
- [005 Game mode UI prototype](tickets/005-game-mode-ui-prototype.md): Prototype at `.wayfinder/prototype/quiz-prototype.html` — mode matrix (Assign/Guess/Sort/Compare), dataset→category→game mode flow, local PNG flag/silhouette assets. Branch: `feature/005-game-mode-ui-prototype`.
- [006 Tauri desktop wrapping](tickets/006-tauri-desktop.md): Tauri v2 (2.12.7), `src-tauri/tauri.conf.json`, one main window 900×700, Vite dev via `devUrl`, tight prod CSP. One-time install: Node.js LTS + Rust. Research branch: `research/006-tauri-desktop`.

## Not yet specified

- Mobile (Capacitor/Cordova) approach for the later phase
- Future game modes beyond v1

### Suggested ticket order (blocking)

1. 004 Vue/Vite setup (foundational)
2. 002 Curate data + 003 Translations (parallel, after 004)
3. 005 UI prototype (after 004, framework known)
4. 001 Host JSON data (independent, anytime)
5. 006 Tauri desktop (after web app is solid)

## Out of scope

- Migrating the old Kivy codebase (it is being replaced, not ported)
- buildozer / python-for-android toolchain (replaced by Vite + Tauri)
- User accounts / sign-in in v1 (deferred to a later version)
- Online-required-only data model (hybrid chosen instead)
- iOS/Android native builds in v1 (web + desktop first)
