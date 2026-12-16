# Task execution

## Bounded agent task

Check that `run_task` is exposed before preparing a task. For a named app or service, use the native app for this device. Use the browser only when the user asks for a website or you verify that no native app exists for the selected platform. An app missing from the catalog is not proof that no app exists; follow [App installation](device-controls.md#app-installation) if the app is missing. Let the task open the installed app. Lead the goal with the app and device: “In the TikTok app on this Android phone, create an account. Do not use the browser.”

Write one task per goal, not a series of tiny steps. Include the end goal, context, constraints and done criteria. For example, if the user wants a ride:

- Before: “Open Uber.”
- After: “In the Uber app, book an UberX from A to B with the work account. Stop before confirming payment and report the fare.”

The calling agent lets the task run, checks status and reviews the result. Step in with `send_task_message`, screenshots or direct device actions only when the task is stuck, asks a question, or fails. Follow the approval, payment and tool restrictions below; direct actions still require the conditions in `mobile-tasks`.

1. Include [Payment handoff](#payment-handoff) in every delegated goal, including retries. Stop before unapproved actions, including entering credentials, data deletion, or messages to third parties. Follow `secure-credentials` for approved `run_task` vault references. Choose bounded settings such as `maxSteps` only if the exposed schema supports them. Keep secrets out of task text and chat. Use monitoring, messaging, cancellation and evidence tools only where exposed. If monitoring is unavailable, report the task ID and last verified status without claiming completion.
   For specific values, pass `outputSchema` to `run_task` at dispatch where exposed and request them in the task goal's final answer; follow `grounded-extraction` for sourcing and verification.
   For passwords and verification codes the user must supply, instruct the task to pause or ask at the input step. Have the user enter them directly in the viewer, not in chat or `send_task_message`. If the embedded viewer is unavailable, direct them to Cloud [Devices → View stream](https://cloud.mobilerun.ai/devices). Wait for the user to confirm they are done before proceeding.
   For signup contact details before submission or at a pause, follow **Signup and verification** in the `mobilerun` skill.
   For a task requested from a country, follow **Phone or task in a country** in `mobilerun` before submitting.
   Follow [App installation](device-controls.md#app-installation) for app setup and the store instruction to put in the goal.
2. Before submitting a task that could reach payment, follow [Payment handoff](#payment-handoff). Submit `run_task` once with the device and instruction. Save the returned task ID and initial status: **submitted is not completed**. Do not resubmit simply to check progress; an ambiguous submission can create a duplicate. Follow the ambiguous-submission guidance below.
3. If the task could reach payment, apply [Payment handoff](#payment-handoff) before the first status read. Poll `get_task_status` where available and allowed by that rule, at a reasonable interval until a terminal status (`completed`, `failed`, or `cancelled`) or the host's time limit.

   On `paused`, stop polling and report the task ID and last verified status; do not automatically resubmit or resume. If the pause reason is not visible, ask the user what the viewer shows; do not fetch a summary to find out. Ask for the reason only, not card details or a screenshot. Obtain any necessary non-payment input. For saved-card approvals, follow [Payment handoff](#payment-handoff), not the `paused` workflow.

   If the task asks a question that can be answered reasonably within scope, use `send_task_message` where available; its delivery is queued, so do not claim the task applied it until verified. Ask only for essential input or an action requiring approval. Use `stop_task` where available if the user requests cancellation; apply the same status rule to verification.
4. For tasks that reached or may have reached payment, apply [Payment handoff](#payment-handoff) before retrieving summaries or evidence. At terminal status, if that guidance permits, retrieve `get_task_summary` where exposed; if unavailable, report the actual status and available output fields from `get_task_status`. See `grounded-extraction` for supporting evidence. Status fields may omit the final message. Without waiting to be asked, report the requested result, device, task ID, actual status, evidence and any remaining user action in the same reply. If still running, report that fact and any next step allowed by the handoff.
5. If the task failed or finished with an ambiguous result, inspect evidence only as allowed by step 4 and retry once with a refined goal if allowed by [Payment handoff](#payment-handoff). Retry only when the prior task is terminal and repeating is safe, within scope and usage limits. Never retry a cancelled task or repeat an external or irreversible action without approval. Do not retry an unresolved submission or a task still running. Poll the retry and report its actual outcome and task ID.
6. Stop a device when the user requests cleanup or the agreed work is finished and stopping is within scope and supported, including one resumed for the task. Cloud iOS devices cannot be stopped. Respect a user's request to leave it running. Reset erases device data; termination is irreversible. Obtain explicit approval for either, describing the data loss first.

## Payment handoff

A pre-checkout fare alone is not payment data. If payment approval may be pending or card details may be visible alongside the fare, skip summaries and evidence. If a restriction applies, name the actual rule; never invent a platform safety restriction to withhold results.

Include this instruction in the delegated goal:

> Stop before any purchase, payment, subscription, or card entry, except a saved-card payment the user approved; a saved-card approval is decided only by the user. Never ask for, read, enter, capture, or relay payment card data. Stop all screen observation during the handoff: no screenshots or UI state.

Before starting a task that could reach payment, tell the user that a saved-card approval may appear in [Cloud Activity](https://cloud.mobilerun.ai/activity) → the task. An unanswered approval expires after 5 minutes and the task ends as `failed`.

Until card exposure can be ruled out, use `get_task_status` only if the connection guarantees metadata-only status (for example, the tool description says messages and output are omitted). If metadata-only status is unavailable or unverified, do not read status or summaries; report the limit and the last safely verified state, and tell the user an approval may be waiting there.

- If metadata-only status shows `running` with `pendingApproval.kind` set to `payment_card`, tell the user to approve or deny there. Never submit the decision on the user's behalf. Approval lets the task continue; denial or expiry ends it as `failed`.
- If the status tool does not expose `pendingApproval` and a task that could reach payment stays `running`, tell the user a payment approval may be waiting there. Do not claim approval is pending. Stop reading task output; do not use summaries, task details, or the viewer to look for an approval.

If a task that could reach payment ends `failed`, ask the user before retrying.

While approval is pending or may be pending, stop screen observation and skip screenshots, UI state, summaries, and recordings. Whenever card exposure is possible or unknown, including after the approval resolves, skip summaries and evidence. Card exposure means a screen may show card numbers, CVV or saved-payment details; a pre-checkout fare alone is not exposure. Use ordinary terminal reporting in step 4 only after card exposure has been ruled out. In direct control, stop at payment and leave it to the user; never handle card data. See the [public task approval docs](https://docs.mobilerun.ai/tasks.md#approvals).

## Example

For “navigate to settings and return battery status”, submit: `run_task({deviceId: "device-id", task: "Open Settings, find the battery status, and report the displayed battery level and charging state. Do not install apps yourself: no app store, no browser downloads, and no sideloading. If an app is missing, stop and report which app. Stop before any purchase, payment, subscription, or card entry, except a saved-card payment the user approved; a saved-card approval is decided only by the user. Never ask for, read, enter, capture, or relay payment card data. Stop all screen observation during the handoff: no screenshots or UI state."})`. Poll `get_task_status` with the returned task ID and report the verified result.

For an ambiguous submission, use `list_tasks` where exposed and inspect matching task status before retrying. If payment is possible, follow [Payment handoff](#payment-handoff) first; skip task history that may contain free-form content. Do not duplicate a task that may still be running; do not assume submission failed.
