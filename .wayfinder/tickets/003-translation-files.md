## Question

What should the translation JSON files look like for EN, ES, and DE?

Context: Simple JSON translation files (one per language, key-value). Need to decide: the complete set of translation keys (UI labels, game mode names, dataset names, category names, messages like "Please select the game details first", "Cancel game?", etc.), the file structure (flat keys or nested), and whether to include a fallback mechanism to English.

Labels: wayfinder:task

## Resolution — resolved

**Translation files created:**
- `src/locales/en.json` — English (44 keys)
- `src/locales/es.json` — Spanish (44 keys)
- `src/locales/de.json` — German (44 keys)

**Structure:** flat key-value JSON, one file per language, identical key sets across all three languages. Keys carried over from the original app (dataset names, categories, game modes, UI labels, dialog messages, settings).

**Keys include:** countries/cities, country/city, flag/silhouette, population/surface/max_elevation/density/latitude/longitude, home/selection/play_game/user_data/settings/user_name, guess/sort/compare/assign, PLAY/save_data/save, ask_cancel_game/ask_exit_app/ask_exit_app_detail, YES/NO, loading_game/continue_game/warning/pl_sel_game/answer_data/end_result, theme/switch/font_scale/nr_questions/reverse_mode/alternative_mode/show_flag/show_silhouette.

**Fallback:** English is the default/fallback language; missing keys fall back to EN at the application layer.

Row count: 44 translation keys per language.

