---
name: device-fleet
description: Use when a Mobilerun MCP request involves multiple cloud phones, regional proxy setup, parallel or queued tasks, uncertain provisioning, or fleet cleanup.
---

# Device fleets

1. **Plan before provisioning.** Use the requested phone count, platform and region; clarify only essentials not already given. Follow `account-and-billing` for creation and billing, and agree on task scope, batch size and cleanup. Check tool availability; do not use a broader profile to work around missing tools.
2. **Pilot one phone.** Verify readiness, app, network settings and a representative task result. Then proceed in small batches. For MCP setup and tasks, plan one call per phone per step, not a bulk call. Pause the rollout if the pilot fails, billing is unclear, or work backs up.
3. **Verify before retrying.** Follow `account-and-billing` for uncertain phone creation and the runbook for uncertain proxy purchases. Check for an existing proxy connection or task before repeating an uncertain write. Poll existing task IDs with backoff; `created` or `queued` is not a reason to resubmit.
4. **Close out.** Always offer to stop or terminate the phones created for the run, as supported. Confirm irreversible actions first. If cleanup is declined or blocked, give the Cloud path and say which phones remain, whether they keep using minutes or incur subscription charges, and what is unverified.

See the [fleet runbook](references/fleet-runbook.md) for tool calls, Cloud fallback and the handoff table.
