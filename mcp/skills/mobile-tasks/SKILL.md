---
name: mobile-tasks
description: Use when a user wants to navigate a Mobilerun device, read its screen, check battery status, change settings, use or test an app, run or inspect a task, or manage a device.
---

# Mobile devices and tasks

## Core loop

1. If this chat has not been onboarded, use `onboarding` first. Use the selected ready device. If no device was selected yet, or the user switches devices, follow onboarding's **First useful run** steps.
2. Use `run_task` for every on-device goal unless the user asks for a specific manual action. Make reasonable interpretations without confirmation. Load [task guidance](references/tasks.md), write the goal, expected output, scope and stopping point, then submit once. For example: create an Apple account on the website, stopping for the user's password or verification code. If `run_task` is missing after discovery, explain the limitation; do not switch to direct controls. Link [Cloud Devices](https://cloud.mobilerun.ai/devices) for the user to [run the task](https://docs.mobilerun.ai/tasks).
3. Where exposed, poll `get_task_status` until terminal, paused, or the host time limit. Retrieve `get_task_summary` at terminal status where exposed. If you cannot verify a final result, report the last verified status and the task ID. Retry only as described in the task guidance. Report the result, device and task ID. Do not narrate tool steps.
4. Use low-level controls (including taps, typing, swipes and UI state) only when the user explicitly asks for a specific manual action or after a task has failed and you have explained the failure. Before falling back, check for partial effects so you don't repeat an action that already took effect. Keep all approval and secret rules in force. For app installs, follow [App installation](references/device-controls.md#app-installation).

## Guardrails

Check that the operation and required arguments are exposed before any optional write, including device lifecycle changes, app installs and task messages. If a tool is absent, do not bypass the profile or use another interface to perform the restricted action.

Tasks use execution credits; devices use capacity or minutes. Respect the user's scope, spending limits and tool/profile restrictions. Task goals must never initiate purchases. Use `account-and-billing` for phone creation and purchases. Never bypass restrictions or expose secrets. Approval does not override included-only or no-commerce restrictions. Ask before plan changes, deleting data or apps (including reset or termination), sending messages or payments to third parties, or entering credentials. Also ask when essential information cannot reasonably be inferred or a task requires user input.

## References

Load only when needed:
- [Task writing, polling and recovery](references/tasks.md): submissions, statuses, results and task messages.
- [Device and low-level controls](references/device-controls.md): readiness, apps, observation and direct actions.
- For capability questions, follow **Look up Mobilerun docs** in `mobilerun`; use `account-and-billing` for plan facts.
