# 006 — Tauri desktop findings (implementation)

**Source:** ticket `.wayfinder/tickets/006-tauri-desktop.md`
**Task:** Wrap the web app as a desktop app with Tauri v2.
**Status:** Scaffolded and configured. Rust toolchain NOT yet installed (one-time dev-machine cost).

## What was done

**Dependencies added** (in `gehoot-web/package.json`):
- `@tauri-apps/api` (runtime) — invoke Tauri commands from JS
- `@tauri-apps/cli` (devDependency) — `tauri dev` / `tauri build` commands

**Tauri project scaffolded** via `npx tauri init --force` → `gehoot-web/src-tauri/`:
- `tauri.conf.json` — app config
- `capabilities/default.json` — v2 security model (`core:default` for `main` window)
- `src-tauri/Cargo.toml`, `src-tauri/src/main.rs`, `src-tauri/build.rs` — Rust side
- `src-tauri/icons/` — app icons (32×32, 128×128, .icns, .ico)

**`gehoot-web/src-tauri/tauri.conf.json` configured per ticket 006:**
| Setting | Value |
|---------|-------|
| productName | "Geo Mega Quiz" |
| identifier | "com.gehoot.app" |
| build.frontendDist | `../dist` |
| build.devUrl | `http://localhost:5173` |
| build.beforeDevCommand | `npm run dev` |
| build.beforeBuildCommand | `npm run build` |
| app.windows[0] | "Geo Mega Quiz", 900×700, resizable, maximizable/minimizable/closable, fullscreen false |
| app.security.csp | tight: `default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; connect-src 'self' ipc:` |
| app.security.devCsp | relaxed for Vite HMR (`localhost:5173`, `ws://localhost:5173`) |

**npm scripts added** (`gehoot-web/package.json`):
- `tauri` — Tauri CLI
- `tauri:dev` — `tauri dev` (starts Vite via beforeDevCommand, opens webview with HMR)
- `tauri:build` — `tauri build` (runs Vite build, embeds `../dist`)

## What's needed to actually run Tauri

**Rust toolchain (one-time developer-machine install):**
1. Install Rust via rustup: `https://rustup.rs/` → `curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh`
2. On Windows: install C++ Build Tools (Visual Studio Build Tools with "C++ build tools" workload) + WebView2 runtime (already on Win10 1803+)
3. Restart terminal, verify: `cargo --version`, `rustc --version`

Then:
- `npm run tauri:dev` — dev mode with HMR
- `npm run tauri:build` — production desktop installer

**End users install nothing** — Tauri ships small native installers (.msi on Windows, .dmg on macOS, .deb/.AppImage on Linux).

**Why Tauri v2:** v1 is end of life; v2's `devPath`/`distDir`/`package` keys are rejected by v2; v2 uses the capabilities + permissions security model (replaces v1 allowlist).

**Skipped:** Tauri plugins (single-window app doesn't need them yet), auto-updater, custom protocols. Add when [desktop-specific features are needed].

## Sources

- Tauri v2 docs: https://tauri.app/v2/guides/
- Tauri config reference: https://tauri.app/v2/references/config/
- Tauri security model: https://tauri.app/v2/guides/security/
- Ticket 006 findings (earlier research): `.wayfinder/findings/006-tauri-desktop-findings.md`
