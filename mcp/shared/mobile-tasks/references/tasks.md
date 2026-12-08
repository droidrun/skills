# Task execution

## Bounded agent task

Check that `run_task` is exposed before preparing a task. For a named app or service, use the native app for this device. Use the browser only when the user asks for a website or you verify that no native app exists for the selected platform. An app missing from the catalog is not proof that no app exists; follow [App installation](device-controls.md#app-installation) if the app is missing. Launch the installed app with `manage_device_apps_start({deviceId, packageName})` if exposed. If the launch tool is missing, let the task open the installed app. Lead the goal with the app and device: “In the TikTok app on this Android phone, create an account. Do not use the browser.”

1. Describe a specific task, app, desired outcome, constraints and stopping point. Include [Payment handoff](#payment-handoff) in every delegated goal, including retries. Stop before actions requiring approval, including entering credentials, data deletion, or messages to third parties. Follow `secure-credentials` for approved `run_task` vault references. Choose bounded settings such as `maxSteps` only if the exposed schema supports them. Keep secrets out of task text and chat. Use monitoring, messaging, cancellation and evidence tools only where exposed. If monitoring is unavailable, report the task ID and last verified status without claiming completion.
   For passwords and verification codes the user must supply, instruct the task to pause or ask at the input step. Have the user enter them directly in the viewer, not in chat or `send_task_message`. If the embedded viewer is unavailable, direct them to Cloud [Devices → View stream](https://cloud.mobilerun.ai/devices). Wait for the user to confirm they are done before proceeding.
   For signup contact details before submission or at a pause, follow **Signup and verification** in the `mobilerun` skill.
   For a task requested from a country, follow **Phone or task in a country** in `mobilerun` before submitting.
   Follow [App installation](device-controls.md#app-installation) for app setup and the store instruction to put in the goal.
2. Submit `run_task` once with the device and instruction. Save the returned task ID and initial status: **submitted is not completed**. Do not resubmit simply to check progress; an ambiguous submission can create a duplicate. Follow the ambiguous-submission guidance below.
3. If the task could reach payment, apply [Payment handoff](#payment-handoff) before the first status read. Poll `get_task_status` where available and allowed by that rule, at a reasonable interval until a terminal status (`completed`, `failed`, or `cancelled`) or the host's time limit.

   On `paused`, stop polling and report the task ID and last verified status; do not automatically resubmit or resume. If the pause reason is not visible, ask the user what the viewer shows; do not fetch a summary to find out. Ask for the reason only, not card details or a screenshot. For a payment pause, follow [Payment handoff](#payment-handoff) before inviting any input. On other pauses, obtain any necessary user input.

   If the task asks a question that can be answered reasonably within scope, use `send_task_message` where available; its delivery is queued, so do not claim the task applied it until verified. Ask only for essential input or an action requiring approval. Use `stop_task` where available if the user requests cancellation; apply the same status rule to verification.
4. For tasks that reached or may have reached payment, apply [Payment handoff](#payment-handoff) before retrieving summaries or evidence. Otherwise, at terminal status retrieve `get_task_summary` where exposed; if unavailable, report the actual status and output fields available from `get_task_status`. See `grounded-extraction` for supporting evidence. Status fields may omit the final message. Report task ID, actual status, observed outcome, evidence and any remaining user action. If still running, report that fact and how to resume monitoring.
5. If the task failed or finished with an ambiguous result, inspect evidence only as allowed by step 4 and retry once with a refined goal before reporting. Retry only when the prior task is terminal and repeating is safe, within scope and usage limits. Never retry a cancelled task or repeat an external or irreversible action without approval. Do not retry an unresolved submission or a task still running. Poll the retry and report its actual outcome and task ID.
6. Stop a device when the user requests cleanup or the agreed work is finished and stopping is within scope and supported, including one resumed for the task. Cloud iOS devices cannot be stopped. Respect a user's request to leave it running. Reset erases device data; termination is irreversible. Obtain explicit approval for either, describing the data loss first.

## Payment handoff

Include this instruction in the delegated goal:

> Pause before any purchase, payment, subscription, or card entry; let the user complete it themselves. Never ask for, read, enter, capture, or relay payment card data. Stop all screen observation during the handoff: no screenshots or UI state. Resume only after the user confirms the payment screen is closed.

For any task that could reach payment, treat the payment window as possible from submission until you can rule out card exposure. Use `get_task_status` during that window only if the connection guarantees metadata-only status (no free-form message or output; for example, the tool description says messages and output are omitted). If metadata-only status is unavailable or unverified, do not read status or summaries; report the limit and the last safely verified state. The user can stop the task and pay in the viewer themselves. If the embedded viewer is unavailable, direct them to Cloud [Devices → View stream](https://cloud.mobilerun.ai/devices).

Confirm the active task is `paused` via metadata-only status, not the viewer, before inviting the user to enter card data. The host must also stop screen observation and not retrieve recordings of the handoff. If observation cannot be stopped, wait until it ends before inviting the user to proceed.

If the task reached or may have reached payment and card exposure is possible or unknown, skip task summaries and evidence. If card exposure has been ruled out, use the ordinary terminal reporting in step 4.

## Example

For “navigate to settings and return battery status”, submit: `run_task({deviceId: "device-id", task: "Open Settings, find the battery status, and report the displayed battery level and charging state. Do not install apps yourself: no app store, no browser downloads, and no sideloading. If an app is missing, stop and report which app. Pause before any purchase, payment, subscription, or card entry; let the user complete it themselves. Never ask for, read, enter, capture, or relay payment card data. Stop all screen observation during the handoff: no screenshots or UI state. Resume only after the user confirms the payment screen is closed."})`. Poll `get_task_status` with the returned task ID and report the verified result.

For an ambiguous submission, use `list_tasks` where exposed and inspect matching task status before retrying. If payment is possible, follow [Payment handoff](#payment-handoff) first; skip task history that may contain free-form content. Do not duplicate a task that may still be running; do not assume submission failed.
