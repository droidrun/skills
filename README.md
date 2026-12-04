# Mobilerun Skills

A monorepo of Mobilerun agent skills and OpenClaw plugins.

## Available Skills

- [mobilerun-routines](./mobilerun-routines) — Build, verify, schedule, and repair routines, Serverless Functions, and sandboxes.
- [mobilerun](./mcp/skills/mobilerun) — Discover the tools exposed by the current connection and find the right Mobilerun capability or Cloud fallback.
- [onboarding](./mcp/skills/onboarding) — Verify a Mobilerun connection and get to the first authorized device.
- [mobile-tasks](./mcp/skills/mobile-tasks) — Use a ready device, run and follow tasks, and check feature requirements.
- [account-and-billing](./mcp/skills/account-and-billing) — Understand phone plans, create requested phones, and handle purchase approvals and billing errors.
- [device-fleet](./mcp/skills/device-fleet) — Pilot and run a fleet, verify proxy setup, and clean up resources.
- [secure-credentials](./mcp/skills/secure-credentials) — Handle app credentials without exposing secrets in chat or task instructions.
- [grounded-extraction](./mcp/skills/grounded-extraction) — Extract data from observed app content and report what could not be verified.
- [ui-controls](./mcp/skills/ui-controls) — Specify precise UI actions in tasks and verify the result when manual control is allowed.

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

1. Create a new directory at the root (e.g. `my-skill/`), or under `mcp/skills/` for a public MCP skill.
2. Add a `SKILL.md` with YAML frontmatter (`name` and `description` required)
3. Add any reference files the skill needs

The packaging workflow builds a `.skill` file for each top-level skill directory, not for skills under `mcp/skills/`.

## Public MCP skills

Plugin bundles copy skills, references and notices from a pinned Git revision.

Run the offline contract checks before changing these files:

```bash
python3 -B -m unittest discover -s tests -v
```

### Source provenance

- **Plugins**: [`droidrun/mobilerun-plugins` at `e91b0dc9a246a5b9be963130a80ae1c15c0dab1c`](https://github.com/droidrun/mobilerun-plugins/tree/e91b0dc9a246a5b9be963130a80ae1c15c0dab1c).

| File here | Upstream source at the revision above |
| --- | --- |
| `mcp/skills/onboarding/SKILL.md` | Plugins: `shared/onboarding-first-device.md`, provider onboarding instructions under `plugins/`, and MCP packaging guidance in `testing/mcp/package_plugins.py`. Host menus and endpoints are not copied. |
| `mcp/skills/onboarding/LICENSE` | Plugins: `LICENSE` (MIT, including copyright notice). |
| `mcp/skills/mobile-tasks/SKILL.md` | Plugins: `shared/skills/mobile-tasks/SKILL.md`. |
| `mcp/skills/mobile-tasks/references/tasks.md` | Plugins: `shared/skills/mobile-tasks/references/tasks.md`. |
| `mcp/skills/mobile-tasks/references/device-controls.md` | Plugins: `shared/skills/mobile-tasks/references/device-controls.md`. |
| `mcp/skills/mobile-tasks/LICENSE` | Plugins: `LICENSE` (MIT, including copyright notice). |

The bundled notices apply to these files only. The Cursor package retains its own Apache-2.0 notice.

## Releasing

The `.skill` zip files are built automatically on every push to `master` and attached to the `latest` GitHub Release.

## Repository Structure

```
├── README.md
├── .github/workflows/           # auto-packaging + mobile-harness sync
├── mcp/skills/                  # public MCP skills copied into plugins
│   ├── mobilerun/
│   ├── onboarding/
│   ├── mobile-tasks/
│   ├── account-and-billing/
│   ├── device-fleet/
│   ├── secure-credentials/
│   ├── grounded-extraction/
│   └── ui-controls/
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

## Reviewing automated updates

The mobile-harness sync opens or updates a PR from
`automation/mobile-harness-sync` to `master`. The proposal records the upstream
commit and does not publish changes directly. Review and merge the PR to trigger
the existing packaging/release workflow. The sync never approves or merges its own changes.

Configure `AUTOMATION_PR_TOKEN` with Contents and Pull requests read/write for
this repository. The organization policy blocking PR creation with the default
`GITHUB_TOKEN` remains unchanged.
