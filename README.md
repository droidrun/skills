# Mobilerun Skills

A monorepo of Mobilerun agent skills and OpenClaw plugins.

## Available Skills

- [mobilerun-functions](./mobilerun-functions) — Write, test, upload, version, and run Serverless Functions; use temporary sandboxes.
- [mobilerun-routines](./mobilerun-routines) — Build, verify, schedule, and repair routines, including triggers, batches, and delivery.
- [mobilerun](./mcp/shared/mobilerun) — Discover the tools exposed by the current connection and find the right Mobilerun capability or Cloud fallback.
- [onboarding](./mcp/shared/onboarding) — Verify a Mobilerun connection and get to the first authorized device.
- [mobile-tasks](./mcp/shared/mobile-tasks) — Use a ready device, run and follow tasks, and check feature requirements.
- [account-and-billing](./mcp/shared/account-and-billing) — Create requested phones and handle existing entitlements and billing errors.
- [device-fleet](./mcp/shared/device-fleet) — Pilot and run a fleet, verify proxy setup, and clean up resources.
- [secure-credentials](./mcp/shared/secure-credentials) — Handle app credentials without exposing secrets in chat or task instructions.
- [grounded-extraction](./mcp/shared/grounded-extraction) — Extract data from observed app content and report what could not be verified.
- [ui-controls](./mcp/shared/ui-controls) — Specify precise UI actions in tasks and verify the result when manual control is allowed.
- [routines](./mcp/shared/routines) — Build routines in Cloud and inspect or pause existing routines when tools are exposed.

### [mobilerun-functions](./mobilerun-functions)

Write, inspect, test, upload, version, and run typed Python Serverless Functions; inspect logs and use temporary sandboxes.

**Install via the skills CLI:**
```bash
npx skills add droidrun/skills --skill mobilerun-functions
```

**Or download the skill directly:**
[mobilerun-functions.skill](https://github.com/droidrun/skills/releases/latest/download/mobilerun-functions.skill)

### [mobilerun-routines](./mobilerun-routines)

Discover, draft, validate, Check, Test run, activate, and repair routines with schedules, authenticated triggers, batches, and delivery.

**Install via the skills CLI:**
```bash
npx skills add droidrun/skills --skill mobilerun-routines
```

**Or download the skill directly:**
[mobilerun-routines.skill](https://github.com/droidrun/skills/releases/latest/download/mobilerun-routines.skill)

### [mobilerun-framework](./mobilerun-framework)

Reference for the Mobilerun Python framework, CLI, device APIs, macros, and repository architecture.

**Install via the skills CLI:**
```bash
npx skills add droidrun/skills --skill mobilerun-framework
```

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

1. Create a new directory at the root (e.g. `my-skill/`), under `mcp/shared/` for a shared MCP skill, or under `mcp/<profile>/` for a profile-specific skill.
2. Add a `SKILL.md` with YAML frontmatter (`name` and `description` required)
3. Add any reference files the skill needs

The packaging workflow builds a `.skill` file for each top-level skill directory, not for skills under `mcp/`.

## Public MCP skills

See [MCP skill layout](mcp/README.md) for shared skills and profile overrides. Plugin bundles copy skills, references and notices from a pinned Git revision.

Run the offline contract checks before changing these files:

```bash
python3 -B -m unittest discover -s tests -v
```

### Source provenance

- **Plugins**: [`droidrun/mobilerun-plugins` at `e91b0dc9a246a5b9be963130a80ae1c15c0dab1c`](https://github.com/droidrun/mobilerun-plugins/tree/e91b0dc9a246a5b9be963130a80ae1c15c0dab1c).

| File here | Upstream source at the revision above |
| --- | --- |
| `mcp/shared/onboarding/SKILL.md` | Plugins: `shared/onboarding-first-device.md`, provider onboarding instructions under `plugins/`, and MCP packaging guidance in `testing/mcp/package_plugins.py`. Host menus and endpoints are not copied. |
| `mcp/shared/onboarding/LICENSE` | Plugins: `LICENSE` (MIT, including copyright notice). |
| `mcp/shared/mobile-tasks/SKILL.md` | Plugins: `shared/skills/mobile-tasks/SKILL.md`. |
| `mcp/shared/mobile-tasks/references/tasks.md` | Plugins: `shared/skills/mobile-tasks/references/tasks.md`. |
| `mcp/shared/mobile-tasks/references/device-controls.md` | Plugins: `shared/skills/mobile-tasks/references/device-controls.md`. |
| `mcp/shared/mobile-tasks/LICENSE` | Plugins: `LICENSE` (MIT, including copyright notice). |

The bundled notices apply to these files only. The Cursor package retains its own Apache-2.0 notice.

## Releasing

The `.skill` zip files are built automatically on every push to `master` and attached to the `latest` GitHub Release.

## Repository Structure

```
├── README.md
├── .github/workflows/           # auto-packaging + mobile-harness sync
├── mobilerun-functions/
│   ├── SKILL.md
│   └── references/
├── mobilerun-routines/
│   ├── SKILL.md
│   └── references/
├── mobilerun-framework/
│   ├── SKILL.md
│   ├── setup-prompt.md
│   └── references/
├── mcp/
│   ├── shared/                 # shared MCP skills
│   └── <profile>/              # optional profile-specific skills and overrides
├── mobilerun-cloud/
│   ├── SKILL.md
│   ├── setup-prompt.md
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

## Reviewing automated updates

The mobile-harness sync opens or updates a PR from
`automation/mobile-harness-sync` to `master`. The proposal records the upstream
commit and does not publish changes directly. Review and merge the PR to trigger
the existing packaging/release workflow. The sync never approves or merges its own changes.

Configure `AUTOMATION_PR_TOKEN` with Contents and Pull requests read/write for
this repository. The organization policy blocking PR creation with the default
`GITHUB_TOKEN` remains unchanged.
