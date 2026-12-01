# Mobilerun Skills

A monorepo of Mobilerun agent skills and OpenClaw plugins.

## Available Skills

- [mobilerun-routines](./mobilerun-routines) — Build, verify, schedule, and repair routines, Serverless Functions, and sandboxes.
- [onboarding](./onboarding) — Verify a Mobilerun connection and get to the first authorized device.
- [mobile-tasks](./mobile-tasks) — Use a ready device, run and follow tasks, and check feature requirements.

### [mobilerun-cloud](./mobilerun-cloud)

Control real Android and iOS phones through the Mobilerun API -- tap, swipe, type, take screenshots, read the UI tree, and manage apps.

**Install via the skills CLI:**
```bash
npx skills add droidrun/skills --skill mobilerun-cloud
```

**Install via npm (as OpenClaw plugin):**
```bash
openclaw plugins install @mobilerun/openclaw-mobilerun
```

**Or download the skill directly:**
[mobilerun-cloud.skill](https://github.com/droidrun/skills/releases/latest/download/mobilerun-cloud.skill)

#### Quick Start

1. Create an account at [cloud.mobilerun.ai](https://cloud.mobilerun.ai)
2. Get an API key from [cloud.mobilerun.ai/api-keys](https://cloud.mobilerun.ai/api-keys)
3. Give the API key to your agent

### [mobile-harness](./mobile-harness)

Portable Android and iOS device-control harness for agents using `mobilerun-core` — local ADB/Portal/Simulator control and Mobilerun cloud devices.

This directory is a mirror of [droidrun/mobile-harness](https://github.com/droidrun/mobile-harness), refreshed by the sync workflow. Contribute changes in the source repository.

**Install via the skills CLI:**
```bash
npx skills add droidrun/skills --skill mobile-harness
```

**Or download the skill directly:**
[mobile-harness.skill](https://github.com/droidrun/skills/releases/latest/download/mobile-harness.skill)

### [mobilerun-assistant](./mobilerun-assistant)

Chat with the Mobilerun assistant through the HTTP API (curl) or SDKs — stream replies, answer questions, and resolve approval cards.

**Install via the skills CLI:**
```bash
npx skills add droidrun/skills --skill mobilerun-assistant
```

**Or download the skill directly:**
[mobilerun-assistant.skill](https://github.com/droidrun/skills/releases/latest/download/mobilerun-assistant.skill)

### [mobilerun-assistant-mcp](./mobilerun-assistant-mcp)

Chat with the Mobilerun assistant through the connected MCP server — send tasks, poll replies, answer questions, and resolve approval cards.

**Install via the skills CLI:**
```bash
npx skills add droidrun/skills --skill mobilerun-assistant-mcp
```

**Or download the skill directly:**
[mobilerun-assistant-mcp.skill](https://github.com/droidrun/skills/releases/latest/download/mobilerun-assistant-mcp.skill)

## Adding a New Skill

1. Create a new directory at the root (e.g. `my-skill/`)
2. Add a `SKILL.md` with YAML frontmatter (`name` and `description` required)
3. Add any reference files the skill needs

The packaging workflow will automatically detect any directory with a `SKILL.md` and build a `.skill` file for it.

## Shared Mobilerun workflow content

Edit `onboarding/`, `mobile-tasks/`, and `mcp-prompts/` here. Plugin bundles sync the native skills from a pinned Git revision. MCP reads the three explicit workflow templates from the same pin. `mcp-prompts/` has no `SKILL.md` and is not packaged as a native skill. Neither consumer reads from the mutable `latest` release.

Run the offline contract checks before changing these files. The archive test uses Bash and `zip`, just like the packaging workflow:

```bash
python3 -B -m unittest discover -s tests -v
```

### Source provenance

- **MCP**: [`droidrun/mobilerun-mcp` at `8c7c9d9ad47baca9b17e3493f65582c505eb5a3e`](https://github.com/droidrun/mobilerun-mcp/tree/8c7c9d9ad47baca9b17e3493f65582c505eb5a3e).
- **Plugins**: [`droidrun/mobilerun-plugins` at `e91b0dc9a246a5b9be963130a80ae1c15c0dab1c`](https://github.com/droidrun/mobilerun-plugins/tree/e91b0dc9a246a5b9be963130a80ae1c15c0dab1c).

| File here | Upstream source at the revision above |
| --- | --- |
| `onboarding/SKILL.md` | Plugins: `shared/onboarding-first-device.md`; common hosted setup (skip sign-in if connected, use the host browser authorization flow, keep secrets out of chat, and resolve workspace approval) from `plugins/claude/skills/onboarding/SKILL.md`, `plugins/openai/skills/onboarding/SKILL.md`, and `plugins/openclaw/skills/onboarding/SKILL.md`; the rule against switching to a broader endpoint from `plugins/cursor/skills/onboarding/SKILL.md`; local bridge credential recovery from `plugins/test-plugin/skills/onboarding/SKILL.md`; no-client-auth case from `testing/mcp/package_plugins.py`. Host menus and endpoints are not copied. |
| `onboarding/LICENSE` | Plugins: `LICENSE` (MIT, including copyright notice). |
| `mobile-tasks/SKILL.md` | Plugins: `shared/skills/mobile-tasks/SKILL.md`. |
| `mobile-tasks/references/tasks.md` | Plugins: `shared/skills/mobile-tasks/references/tasks.md`. |
| `mobile-tasks/references/device-controls.md` | Plugins: `shared/skills/mobile-tasks/references/device-controls.md`. |
| `mobile-tasks/references/features.md` | Plugins: `shared/skills/mobile-tasks/references/features.md`. |
| `mobile-tasks/LICENSE` | Plugins: `LICENSE` (MIT, including copyright notice). |
| `mcp-prompts/get-started.md` | MCP: `packages/tools/src/prompts/get-started.md` (body), `packages/tools/src/prompts.ts` (metadata). |
| `mcp-prompts/run-and-follow-task.md` | MCP: `packages/tools/src/prompts/run-and-follow-task.md` (body), `packages/tools/src/prompts.ts` (metadata). |
| `mcp-prompts/check-existing-task.md` | MCP: `packages/tools/src/prompts/check-existing-task.md` (body), `packages/tools/src/prompts.ts` (metadata). |
| `mcp-prompts/LICENSE` | MCP: `LICENSE` (Apache-2.0, including copyright notice). |

The bundled notices apply to these files only. The Cursor package retains its own Apache-2.0 notice.

## Releasing

The `.skill` zip files are built automatically on every push to `master` and attached to the `latest` GitHub Release.

## Repository Structure

```
├── README.md
├── .github/workflows/           # auto-packaging + mobile-harness sync
├── mobilerun-cloud/
│   ├── SKILL.md
│   └── references/
├── mobilerun-assistant/
│   └── SKILL.md
├── mobilerun-assistant-mcp/
│   └── SKILL.md
├── mobile-harness/              # mirror of droidrun/mobile-harness
│   ├── SKILL.md
│   ├── AGENTS.md
│   └── ...
```
