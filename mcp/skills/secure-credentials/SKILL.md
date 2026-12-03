---
name: secure-credentials
description: Use when a Mobilerun task needs a stored credential, a login form has ambiguous fields, or task output may contain a secret.
---

# Secure credentials

Credential references keep raw values out of the host's task text. They do not prevent the on-device agent from entering a password into the wrong field.

## Find the credential and preflight the form

1. If given an app label rather than a package, match the label to its `package_name` with `list_apps_on_device({deviceId})`, where exposed. Look for its vault entry with `list_credentials({packageName})` and match `credentialName` in the returned metadata. If there is no match, use `list_credentials({})` to look for the expected name across packages. A generic name like `login` under a generic package does not identify the right account. Ask the user to confirm the package and credential name when the match is ambiguous; never try candidates in turn.
2. Before supplying the credential, inspect the target form without it. Read visible password rules (for example, minimum length or an uppercase requirement). Vault metadata cannot tell you whether the password meets those rules. If a mismatch is known, or the form rejects the password, stop and ask the user to resolve it. Do not reveal, modify, or repeatedly submit the password to test it.
3. Before entering credentials, obtain the user's approval. If `run_task` exposes `credentials`, pass only the confirmed reference: `credentials: [{packageName: "<vault package>", credentialNames: ["<confirmed name>"]}]`. The vault package and the target app package can differ; identify the target app separately in the goal. If `run_task` or `credentials` is missing, direct the user to Cloud **Credentials** to manage the stored entry, or to **Devices → View stream** to sign in manually. Never substitute raw values in the task or chat.

## Put the field constraint in the `run_task` goal

> In the specified marketplace app, open the sign-in form. Identify the Email and Password fields separately. Use only the approved non-secret identifier for Email. Immediately before entering the stored password, verify that focus is on the masked Password field. Never type a secret into a non-password field, even if it is the only field visible. If you cannot verify the app, field, or focus, stop and report what is missing without quoting any credential. Do not reveal the password with a visibility toggle or include credentials in thoughts, screenshots you request, or results. Report only the login outcome or a non-sensitive blocker.

## Handle suspected exposure

Never echo secrets. Treat task artifacts as potentially sensitive: do not relay raw status, thoughts (including `lastResponse.thought` when present), trajectory, UI state, or unreviewed screenshots. On suspected exposure, stop further credential entry and do not retry. Tell the user which task and surface were affected without repeating the value. If a Cloud agent started the active task, direct the user to cancel it from the agent run. For other active tasks, call `stop_task({taskId})` only if exposed and the user agrees; otherwise direct them to Cloud **Activity** → task → **Cancel task** where eligible. Check the task status to verify the task stopped before reporting it contained. Have the user rotate the credential before reuse.

Load the `mobile-tasks` skill by name for task submission and monitoring.
