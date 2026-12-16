---
name: secure-credentials
description: Use when a Mobilerun task needs a stored credential, a login form has ambiguous fields, or task output may contain a secret.
---

# Secure credentials

Keep passwords and verification codes out of chat and task messages. Never ask the user to paste passwords in chat. Credential listing returns metadata, not saved secret values. Pass references to the task. Vault references do not prevent entry into the wrong field.

## Sign in safely

Check whether `run_task` is available before preparing a task. If it is unavailable, skip the task steps below and have the user sign in directly via Cloud [Devices → View stream](https://cloud.mobilerun.ai/devices). Do not ask for the secret in chat.

1. When a task needs a login, call `list_credentials` with the optional `packageName` filter to find the matching vault package and credential name. It returns metadata and names, never credential values. Confirm ambiguous matches with the user; never try candidates in turn. The vault package and target app can differ.
2. If no matching login is saved, ask the user to save one in [Cloud Credentials](https://cloud.mobilerun.ai/credentials), or enter it directly in the [device viewer](https://cloud.mobilerun.ai/devices). Do not use a raw secret as a substitute.
3. Obtain approval before entering a stored login. Pass the confirmed reference in the goal-level `run_task` call: `credentials: [{packageName: "<vault package>", credentialNames: ["<confirmed name>"]}]`. Tell the task to verify the app and that the masked Password field has focus immediately before entering the password. Never type a secret into a non-password field, use a visibility toggle, or include it in task output or evidence. If the app, field, or focus cannot be verified, stop. If a known password rule is not met or the form rejects it, stop; do not reveal, modify, or repeatedly submit it.
4. If the connection does not expose the required tools, have the user manage the login in Cloud Credentials or enter it directly in the device viewer.

## Handle suspected exposure

Never echo secrets. Treat task artifacts as potentially sensitive: do not relay raw status, thoughts (including `lastResponse.thought` when present), trajectory, UI state, or unreviewed screenshots. On suspected exposure, stop further credential entry and do not retry. Tell the user which task and surface were affected without repeating the value. If a Cloud agent started the active task, direct the user to cancel it from the agent run. For other active tasks, call `stop_task({taskId})` only if exposed and the user agrees; otherwise direct them to Cloud **Activity** → task → **Cancel task** where eligible. Check the task status to verify the task stopped before reporting it contained. Have the user rotate the credential before reuse.

Load the `mobile-tasks` skill by name for task submission and monitoring.
