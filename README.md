<div align="center">
  <img src="assets/hero-banner.svg" alt="Muse Code Linux — Sovereign Coding Agent Harness" width="100%" />
</div>

# Muse Code Linux (`muse-code-linux`)

Reproducible Linux AppImage builder and SHA-256 verification wrapper for Meta's Muse Code CLI agent.

## What It Does

- **Reproducible AppImage Packaging**: Builds standalone Linux AppImage bundles via `build-appimage.sh`, `packaging/AppRun`, `packaging/muse-code.desktop`, and `.github/workflows/build.yml`.
- **Interactive Terminal Harness**: Includes `bin/muse-code-linux-tui` and maps to the ZothOS v3.4 CLI binary (`/usr/local/bin/muse`).
- **Local-First & Multi-Provider Model Routing**: Switches between local Ollama models (`qwen2.5-coder`, `deepseek-r1`, `hermes3`) on `http://127.0.0.1:11434` and external API providers when configured.
- **Deterministic Diffing, Verification & Memory Sync**: Previews unified git/AST diffs with single-command rollback, runs test/lint verification loops, and integrates with Neuro-Memory STDP Engram Sync (`:8094`) and Zoth Studio (`http://127.0.0.1:3000/tools/muse-code-linux`).

## Tech Stack & Structure

- **Tool ID**: `muse-code-linux` (Category: `Sovereign AI & Coding Agents`, ZothOS v3.4)
- **Primary Language & Packaging**: Shell (`build-appimage.sh`, `packaging/AppRun`), JavaScript, GitHub Actions (`.github/workflows/build.yml`)
- **Local Loopback Endpoints**: `http://127.0.0.1:11434` (Ollama), `http://127.0.0.1:3000/tools/muse-code-linux` (Zoth Studio), `:8094` (Neuro-Memory STDP Engram Sync)

| Path | Purpose |
| :--- | :--- |
| `build-appimage.sh` | Reproducible Linux AppImage build and SHA-256 verification script |
| `bin/muse-code-linux-tui` | Terminal UI harness executable for Muse Code on Linux |
| `packaging/AppRun` | AppImage entrypoint script |
| `packaging/muse-code.desktop`, `packaging/muse-code.png` | Desktop entry and application icon |
| `.github/workflows/build.yml` | CI workflow for AppImage builds |
| `assets/` | `hero-banner.svg`, `hero.png`, `muse-mark.svg`, `social-card.png` |
| `public/assets/` | Video renders (`gpu-ad-15s.mp4`, `gpu-ad-vertical-9x16.*`), `gpu-bento-feature.png`, and `.glb` 3D assets |
| `LICENSE` | Repository license |

## Quickstart

Clone the repository and run the AppImage build script or launch the TUI wrapper directly:

```bash
git clone https://github.com/NullAITech/muse-code-linux.git
cd muse-code-linux
chmod +x build-appimage.sh bin/muse-code-linux-tui
./build-appimage.sh
```

To start the terminal harness directly:

```bash
./bin/muse-code-linux-tui
```

## Live URL

- **Zoth Studio Workspace**: [https://zoth.tech](https://zoth.tech) ([Tool Route](https://zoth.tech/tools/muse-code-linux))

---

Engineered by Neal Frazier Tech ([@1nc0gn30](https://github.com/1nc0gn30)) • [NullAI Platform](https://nullai.tech)

---

**Ecosystem:** [nullai.tech](https://nullai.tech) · [zoth.tech](https://zoth.tech) · [1nc0gn30.si](https://1nc0gn30.si) · [nealfrazier.tech](https://www.nealfrazier.tech)
