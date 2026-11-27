# 001 — Host JSON data findings

**Source:** ticket `.wayfinder/tickets/001-host-json-data.md` (no file yet; map lists it as independent/anytime)
**Task:** Decide where to host the curated quiz JSON data files so the web app can fetch them at runtime (hybrid offline/online model).
**Constraints:** Python developer (not a web expert); AI-agent friendly; simple, well-documented; free or low-cost; v1 scope.

## Recommendation: GitHub Pages

**Why:**
- The repo is already a git repository on GitHub — no new account or infrastructure needed [vitejs.dev/guide/static-deploy#github-pages].
- GitHub Pages is free for public repos and serves static files over HTTPS [vitejs.dev/guide/static-deploy#github-pages].
- Vite's official deploy guide documents GitHub Pages explicitly, including a ready-to-copy GitHub Actions workflow [vitejs.dev/guide/static-deploy#github-pages].
- AI-agent friendly: standard, minimal configuration, no proprietary CLI to learn.
- JSON files live in the repo alongside the app and are served at predictable URLs (e.g. `https://<user>.github.io/<repo>/data/countries.json`).

**Deployment target:** Deploy the whole `gehoot-web/` app (including bundled JSON) to GitHub Pages at `https://<user>.github.io/gehoot/`.

**Vite config changes needed:**
- Set `base: '/gehoot/'` in `vite.config.ts` so asset paths resolve under the repo subpath [vitejs.dev/guide/static-deploy#github-pages].
- Keep `outDir: 'dist'` (Vite default) — the GitHub Actions workflow uploads `./dist` [vitejs.dev/guide/static-deploy#github-pages].

**GitHub Actions workflow:** `.github/workflows/deploy.yml` — on push to `main`, install deps, run `npm run build`, upload `dist`, deploy to Pages [vitejs.dev/guide/static-deploy#github-pages].

**Runtime data fetching:** Views currently `import countries from '../data/countries.json'`. For a fetch-based model, move JSON to `public/data/` (Vite copies `public/` as-is to `dist/`) and `fetch('/data/countries.json')` at runtime [vitejs.dev/guide/static-deploy].

**Skipped:** Netlify/Vercel/Cloudflare/Surge — all valid but require new accounts/CLIs; GitHub Pages is the simplest given the existing repo [vitejs.dev/guide/static-deploy]. Add when [GitHub Pages is insufficient or a custom domain is needed].

**Sources:**
- Vite static deploy: https://vitejs.dev/guide/static-deploy
- Vite config base: https://vitejs.dev/guide/static-deploy#github-pages
- Vite public dir: https://vitejs.dev/guide/assets#the-public-directory
