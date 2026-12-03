---
name: mobile-tasks
description: Use when a user wants to navigate a Mobilerun device, read its screen, check battery status, change settings, use or test an app, run or inspect a task, or manage a device.
---

# Mobile devices and tasks

## Core loop

1. Pick the best ready device for the goal; use `list_devices` and `get_device` as needed. Respect an explicitly requested device and platform. If none is ready, resume a suitable stopped device when supported; it may consume device minutes or capacity. Stop it when the work is done if stopping is in scope and supported, unless the user wants it left running. Cloud iOS devices cannot be stopped or resumed. Wait until `ready` before `run_task`, using the [bounded readiness procedure](references/device-controls.md).
2. Make reasonable interpretations without confirmation. Before submitting with `run_task`, check that it is exposed. If it is missing, explain the limitation and offer an exposed alternative within scope. Load [task guidance](references/tasks.md), write the goal, expected output, scope and stopping point, then submit once. For example: open Settings and report the displayed battery level and charging state.
3. Where exposed, poll `get_task_status` until terminal, paused, or the host time limit. Retrieve `get_task_summary` at terminal status where exposed. If you cannot verify a final result, report the last verified status and the task ID. Retry only as described in the task guidance. Report the result, device and task ID. Do not narrate tool steps.
4. Use low-level controls only when explicitly requested or clearly better for a trivial atomic action. Never tell the user to perform the goal manually while tasks are available.

## Guardrails

Check that the operation and required arguments are exposed before any optional write, including device lifecycle changes, app installs and task messages. If a tool is absent, do not bypass the profile or use another interface to perform the restricted action.

Tasks use execution credits; devices use capacity or minutes. Respect the user's scope, spending limits and tool/profile restrictions. Task goals must never initiate purchases. Route every new cloud phone and account purchases through `account-and-billing`, even if the user already asked to create a phone. For other new devices, obtain approval unless the user already authorized creation. Never bypass restrictions or expose secrets. Approval does not override included-only or no-commerce restrictions. Ask before plan changes, deleting data or apps (including reset or termination), sending messages or payments to third parties, or entering credentials. Also ask when essential information cannot reasonably be inferred or a task requires user input.

## References

Load only when needed:
- [Task writing, polling and recovery](references/tasks.md): submissions, statuses, results and task messages.
- [Device and low-level controls](references/device-controls.md): readiness, apps, observation and direct actions.
- [Feature requirements and errors](references/features.md): account limits, entitlements and troubleshooting.
