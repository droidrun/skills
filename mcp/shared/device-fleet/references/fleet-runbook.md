# Fleet runbook

## Pilot and scale

For example, for 20 Android phones in Germany, follow **Phone or task in a country** in `mobilerun`. Use the authorized total and test one phone before the other 19. Use **Phone creation** in `account-and-billing` for the pilot and later batches. With the device IDs, follow `onboarding` for readiness and the viewer before setup or tasks.

For the pilot, follow **App installation** in the `mobile-tasks` device-controls reference for the approved app before submitting the task. After the pilot, keep batches within available capacity; idle phones may still bill.

## Verify the region and proxy separately

Use **Phone or task in a country** in `mobilerun` for proxy selection, attachment, and verification. If device country is a separate requirement, verify it with `list_devices` when available; the create request alone is not proof of region. Where needed, check language and timezone with `configure_device_get_language` and `configure_device_get_timezone`.

## Tasks and lagging status

For payment pauses or possible card exposure, follow **Payment handoff** in the `mobile-tasks` task guidance before reading status, summaries, or evidence.

- Follow `mobile-tasks` for bounded task instructions. Submit `run_task` once per device and record the returned task ID. On an uncertain submission, inspect device-scoped `list_tasks({deviceId})` and check matching task IDs with `get_task_status({taskId})`; do not resubmit while the first attempt could exist.
- Expect `queued` and `created` before execution. They may reflect limited concurrency; status alone does not establish why a task is waiting. Poll existing IDs in rounds with increasing intervals (for example 5, 10, then 20 seconds, capped at 30), within the host's time budget. Hold the next batch if tasks are piling up. Stop polling on `paused` and surface it to the user. Do not equate observed app changes or agent output with a terminal status; status may lag. At `completed`, `failed` or `cancelled`, fetch `get_task_summary({taskId})` if exposed. If polling ends first, report the last verified status and ID.
- A missing or null `streamUrl` is not proof the task or phone failed. If the viewer link fails or the phone is missing, report the last verified state and link [Devices](https://cloud.mobilerun.ai/devices).

## Cleanup and handoff

Offer `manage_device_stop({deviceId})` for supported per-minute phones or `terminate_device({deviceId})` only after explicit approval for irreversible deletion. For a billed proxy, give the user the cancellation path in Cloud. Verify the resulting state instead of reporting a request as complete. Do not remove resources the user supplied. If a tool is absent, returns 403 or says the action is unsupported, use the Cloud dashboard reference in the `account-and-billing` skill for the exact stop, delete or cancel controls.

Keep one row per device, proxy or task created for the run. Link related IDs in the table. Include uncertain writes even if they did not return an ID. Do not include credentials or stream tokens.

| Resource | Name or ID | Related IDs | Last verified state | Billing or next action |
| --- | --- | --- | --- | --- |
| Phone | device ID | proxy ID, task ID | Ready, stop requested, stopped, or terminated | Runs on minutes, subscription remains active, or billing unverified |
| Proxy | proxy ID | device ID | Connected, cancelled, or cancellation unverified | Cancel in Cloud if still billed and not needed |
| Task | task ID | device ID | Actual status and brief result | Continue polling if unresolved |

If the user declines cleanup or it cannot be verified, give them the relevant Cloud controls from `account-and-billing` and call out ongoing charges: running per-minute phones keep using minutes; uncancelled subscriptions keep billing on their own schedule. A scheduled cancellation is not an immediate stop.
