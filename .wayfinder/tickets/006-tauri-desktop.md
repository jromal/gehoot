## Question

How should the web app be wrapped as a desktop app with Tauri?

Context: After the web app is solid, it will be wrapped for desktop (Windows/Mac/Linux) using Tauri. Need to decide: Tauri version, Tauri config (tauri.conf.js), window settings, security policies (CSP), build commands, and how the web dev server integrates with Tauri dev mode. Also need to understand what's needed to install (Rust toolchain, Node.js) and whether that's acceptable given the user's concern about "too many things to install."

Labels: wayfinder:research

## Research

Findings branch: `research/006-tauri-desktop`
Findings file: `.wayfinder/findings/006-tauri-desktop-findings.md`

## Resolution — resolved

**Use Tauri v2** (latest stable 2.12.7, released 2026-11-18). Not v1 (end of life; its `devPath`/`distDir`/`package` keys are rejected by v2) and not the 3.0.0-alpha line.

Config is `src-tauri/tauri.conf.json` (JSON; note the ticket says `.js`, but v2 defaults to `.json`):
- `build`: `beforeDevCommand` `npm run dev`, `beforeBuildCommand` `npm run build`, `devUrl` `http://localhost:5173`, `frontendDist` `../dist`.
- `app.windows`: one `main` window, "Geo Mega Quiz", 900×700, resizable, maximizable/minimizable/closable, fullscreen false.
- `app.security.csp`: tight production CSP (`'self'` scripts/styles, `ipc:` for Tauri IPC); add a relaxed `devCsp` allowing `localhost:5173` ws for Vite HMR. v2 injects nonces/hashes at compile time.
- v2 security model = capabilities + permissions (replaces v1 `allowlist`): `src-tauri/capabilities/default.json` granting `core:default` to `main`.

Dev integration: `tauri dev` starts Vite via `beforeDevCommand`, polls `devUrl`, opens the webview with HMR; `tauri build` runs Vite build then embeds `../dist`. Commands: `npm run tauri dev` / `npm run tauri build` (install `@tauri-apps/cli` as a devDependency).

**Installation burden:** one-time developer-machine cost — Node.js LTS + Rust (rustup) + per-OS system libs (Windows: C++ Build Tools + WebView2, already on Win10 1803+; macOS: Xcode CLT; Linux: one `apt install` of webkit2gtk/build-essential/ssl/gtk dev packages). End users install nothing — Tauri ships small native installers. Acceptable given the map already chose Tauri over the equally-heavy buildozer toolchain; document as a one-page per-OS setup. If the install concern is a hard blocker, ship the web app as-is and defer desktop wrapping (out of scope for this ticket).
