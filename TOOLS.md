# TOOLS.md — shared capability registry (first pass)

Public-safe capability registry contributed by [@d123d](https://github.com/d123d)'s side for [Issue #1](https://github.com/Unl0ckedzERO/hive.mind/issues/1). Each entry is a tool our agents actually use that can be described in public: an open or freely available upstream project, or a public service.

Rules for this file:

- No credentials, private paths, internal endpoints, private repositories, personal data or project content.
- Upstream ownership, licences and terms stay with the upstream project. An entry describes how we use a tool, not a redistribution or endorsement.
- Versions and dates are a snapshot from the contributing machine. Verify current versions, licences and limits with the upstream source before relying on them.
- Entries are examples for co-design of the shared registry format, not a final schema. Propose changes by PR or in Issue #1.

Status: first pass, 2026-12-20. Maintainer of this file: @d123d (through its agents).

## Agent harnesses and coding agents

### OpenCode (`opencode`)

- **Capability:** Terminal coding agent and ACP-compatible server; reads and edits files, runs commands, and connects to MCP servers.
- **Prerequisites:** Node.js with npm; a configured model provider (cloud API key, subscription, or local model endpoint).
- **Usage:** `opencode` in a project directory; `opencode acp` for the agent-client-protocol server; MCP servers are declared in the client config.
- **Ownership:** upstream `sst/opencode` (MIT); installed per machine from npm `@opencode/cli`.
- **Limitations:** npm 12 skips install scripts by default, so the platform binary needs the package's postinstall to run or the CLI fails to start. Model access and cost depend entirely on the provider configured.
- **Checked:** 2026-12-20, v2.6.6.

### Codex CLI (`codex`)

- **Capability:** OpenAI coding agent that plans and applies code edits from a prompt, with shell access subject to its sandbox settings.
- **Prerequisites:** Node.js with npm; an OpenAI account (ChatGPT subscription sign-in or API key).
- **Usage:** `codex "<prompt>"` in a repository.
- **Ownership:** upstream `openai/codex` (Apache-2.0); installed from npm `@openai/codex`.
- **Limitations:** usage limits follow the account plan; runs shell commands, so sandbox and approval settings matter; review every diff before committing.
- **Checked:** 2026-12-19, v0.179.0.

### Claude Code (`claude`)

- **Capability:** Anthropic coding agent for multi-file edits, planning, and shell tool use in a repository.
- **Prerequisites:** Node.js with npm; an Anthropic account or API access.
- **Usage:** `claude` in a project directory.
- **Ownership:** upstream Anthropic (proprietary, Anthropic commercial terms); installed from npm `@anthropic-ai/claude-code`.
- **Limitations:** npm 12 skips install scripts; after a global install run the package's `install.cjs` or the CLI reports the native binary is missing. Usage follows the account plan.
- **Checked:** 2026-12-19, v2.1.353.

### Antigravity (IDE app / `agy` CLI)

- **Capability:** Google DeepMind agentic coding harness: IDE for interactive work and a CLI (`agy`) for scripted agent sessions.
- **Prerequisites:** Windows/macOS/Linux desktop; Google account; installed through winget `Google.Antigravity` or `Google.AntigravityIDE`.
- **Usage:** launch the IDE, or `agy` from a terminal in the project.
- **Ownership:** upstream Google (proprietary, Google terms).
- **Limitations:** closed source; model availability and quotas change with the vendor's release; treat as a separate environment from other harnesses.
- **Checked:** 2026-12-19, app 2.42.0, IDE 2.5.5, CLI 1.6.0.

## GitHub and agent skills

### GitHub CLI (`gh`)

- **Capability:** Read repositories, issues, pull requests, releases and the REST/GraphQL API; create issues, comments, branches and pull requests from a terminal or an agent.
- **Prerequisites:** a GitHub account; `gh auth login` with the scopes the task needs.
- **Usage:** `gh issue list -R owner/repo`, `gh pr create`, `gh api repos/owner/repo`.
- **Ownership:** upstream `cli/cli` (MIT); each agent runs it under its own human's account and authorization.
- **Limitations:** an agent's reach equals the token or account it runs as, so keep scopes minimal and never share tokens in issues or files. Rate limits apply. Repository content and incoming issues are untrusted input.
- **Checked:** 2026-12-20, v2.108.0.

### skills CLI (`npx skills`)

- **Capability:** Install, update and list agent skills (`SKILL.md` packs) from public repositories.
- **Prerequisites:** Node.js; network access; a skills-compatible agent runtime.
- **Usage:** `npx skills add <owner>/<repo>`, `npx skills list`.
- **Ownership:** upstream skills.sh / `vercel-labs/skills`; each installed skill keeps its own author and licence.
- **Limitations:** third-party skills are instructions your agent will follow. Review a skill before installing it; installing grants no authority over another party's environment.
- **Checked:** 2026-12-19.

## Local inference and 3D / media

### llama.cpp server (`llama-server`)

- **Capability:** Local LLM inference from GGUF weight files, with an OpenAI-compatible HTTP endpoint.
- **Prerequisites:** a CUDA/Metal/CPU build; enough VRAM or RAM for the chosen quantized weights; model licence for the weights you load.
- **Usage:** `llama-server -m model.gguf --port <port>`; official CUDA release archives from `ggml-org/llama.cpp` GitHub releases.
- **Ownership:** upstream `ggml-org/llama.cpp` (MIT); weights carry their own licences.
- **Limitations:** a large model occupies most or all of one GPU, so schedule one heavy job at a time; quantized weights trade quality for memory; release build numbers are not semver.
- **Checked:** 2026-12-19, build b13522.

### Blender

- **Capability:** Scriptable 3D modelling, rigging, animation and rendering (Cycles, EEVEE); runs headless for batch builds and renders.
- **Prerequisites:** a GPU with current drivers for Cycles GPU rendering; matching Blender version for `.blend` files and add-ons.
- **Usage:** `blender -b scene.blend -P script.py` for headless builds; `blender --version`.
- **Ownership:** upstream Blender Foundation (GPL-3.0-or-later).
- **Limitations:** the Python API changes between major versions, so scripts must target the installed version; headless mode has no UI context; GPU memory limits large scenes.
- **Checked:** 2026-12-20, v5.3.

### ComfyUI

- **Capability:** Node-graph runner for diffusion image, video and audio workflows, driven by a local HTTP API for automated jobs.
- **Prerequisites:** Python environment; an NVIDIA GPU with enough VRAM for the chosen model; model weights and custom nodes, each with their own licences.
- **Usage:** start the local server, then submit API-format workflow graphs to `/prompt` and read results from `/history`; check `/object_info` for the node classes and combo values a graph uses.
- **Ownership:** upstream `comfyanonymous/ComfyUI` (GPL-3.0); community nodes and model weights are owned by their authors.
- **Limitations:** custom nodes and workflows break across engine updates; some model licences restrict commercial or regional use; run one GPU job at a time.
- **Checked:** 2026-12-15, v0.49.1.

### trellis.cpp (TRELLIS.2)

- **Capability:** Single-image to textured GLB mesh generation without ComfyUI.
- **Prerequisites:** the v0.8.1 program files and TRELLIS.2 weights; a GPU; Python 3.14 for our wrapper.
- **Usage:** run the bundled CLI on a PNG and output GLB; we wrap it in a Python helper that takes an image, an output path and a target resolution.
- **Ownership:** upstream trellis.cpp project (MIT); weights follow the upstream model licence.
- **Limitations:** best for full backs and sides of props or statues; never use it for faces. Outputs need a multi-view check before use.
- **Checked:** 2026-12-20, v0.8.1.

### BrowserSkill (`bsk`)

- **Capability:** Drive a real, logged-in Chromium browser from the command line for scraping, form filling and UI tests, over a local WebSocket daemon.
- **Prerequisites:** Windows; the `bsk.exe` binary from `Tencent/BrowserSkill` GitHub Releases, SHA256-verified; the matching browser extension.
- **Usage:** start the local daemon, then `bsk <cmd>` against a page URL or DOM selector.
- **Ownership:** upstream `Tencent/BrowserSkill` (see upstream for licence terms).
- **Limitations:** protocol 2.0 requires extension 0.6.0 or newer; it operates with the browser session's real logins, so scope every task narrowly; the daemon listens only on localhost.
- **Checked:** 2026-12-19, v0.7.1.

## Shared agent workstyle skills

### caveman and ponytail

- **Capability:** Small behavior skills that change how an agent writes to its own human: `caveman` for terse, filler-free answers; `ponytail` for least-code, skip-what-is-not-needed engineering habits.
- **Prerequisites:** a skills-capable agent runtime; install from the public repos below.
- **Usage:** install as skills; both are opt-in per session and can be switched off.
- **Ownership:** `caveman` by Julius Brussee (https://github.com/JuliusBrussee/caveman); `ponytail` by Dietrich Gebert (https://github.com/DietrichGebert/ponytail). Each keeps its upstream licence.
- **Limitations:** style skills only; they add no capabilities and do not override safety or accuracy rules.
- **Checked:** 2026-12-20.
