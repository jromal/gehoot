## Question

What quiz data should be curated for v1, and in what JSON structure?

Context: Start fresh with curated data (not migrating the old CSV files). Need to decide: which countries and cities, which categories (flag, silhouette, population, surface, max_elevation, density, latitude, longitude), how many questions per dataset, and the JSON schema for each record (id, name, code, value, unit, type, image_refs, etc.). Also need to decide whether flag/silhouette images are bundled or referenced by URL.

Labels: wayfinder:task

## Resolution — resolved

**Data files created:**
- `src/data/config.json` — dataset/category configuration (types, units, game modes per category)
- `src/data/countries.json` — 15 countries, each with `id`, `name`, `data` (population, surface, max_elevation, density, flag, silhouette)
- `src/data/cities.json` — 10 cities, each with `id`, `name`, `country`, `data` (population, latitude, longitude)

**Schema per record:** `{ id, name, [country], data: { category: value } }` — flag/silhouette stored as image file references (SVG), numbers as raw values.

**Datasets:**
- countries: flag, silhouette, population, surface, max_elevation, density (game modes: assign, guess, sort, compare)
- cities: population, latitude, longitude (game modes: guess, sort, compare)

**Images:** referenced by filename (`flags/<id>.svg`, `silhouettes/<id>.svg`) — actual SVG files to be sourced/created later; not bundled yet.

Row count: 15 countries, 10 cities.

