---
# Modified from mobilerun-mcp: metadata added; prompt body unchanged.
name: run-and-follow-task
title: Run and follow a device task
description: Start a task and follow it through to its result.
requiredTools:
  - list_devices
  - get_device
  - run_task
  - get_task_status
  - get_task_summary
---
Help me complete a task on a Mobilerun device. Use list_devices and get_device to find a ready device; if the choice is ambiguous, ask rather than guessing. Formulate the task in plain language with the goal and necessary context. If I request structured data, outputSchema is a JSON Schema for the result, not a prefilled answer.

Explain that tasks use existing account quota and act in selected apps. run_task returns immediately with an ID and initial status, typically queued or created; it does not return the final answer. Submit once and retain the ID; do not submit it again merely to check progress.

Use get_task_status to follow queued, created, running, or cancelling tasks, within a reasonable time and tool-call budget. Space checks if a real delay mechanism is available; do not pretend to wait or promise background monitoring.

For completed, failed, or cancelled tasks, stop checking and use get_task_summary to retrieve message and output: some profiles expose only status, steps, and succeeded through get_task_status. Report the actual answer or failure; output may be null if no structured output was returned. If paused, stop and report that it may need attention. If the budget or timeout is reached, report the last verified status and task ID without claiming completion.
