# Fleet runbook

## Pilot and scale

For example, for 20 Android phones in Germany, confirm whether “in Germany” means device country, proxy region, device location, language or time zone. Agree on the authorized total and test one phone before the other 19. For the pilot and each later batch, use **Phone creation** in the `account-and-billing` skill’s Cloud dashboard reference. The user chooses billing and confirms creation in Mobilerun Cloud. Resume with the device IDs and wait for `get_device({deviceId})` to report `ready` before setup or tasks.

For the pilot, verify the approved app using `list_apps_on_device({deviceId})`. If installation is needed, use `manage_device_apps_install` if exposed, with `deviceId` and either the Android `packageName` or the iOS `bundleId`; otherwise ask the user to install it in [Devices](https://cloud.mobilerun.ai/devices) → **Manage device** → **Apps**. Verify installation before submitting the task. After the pilot, limit each batch to what the workspace can use; idle phones may still bill.

If phone creation is uncertain, check for existing devices before the user retries in Cloud. For an uncertain `connect_buy_proxy`, check `connect_get_proxy({proxyId})` if an ID was returned, or compare the current `connect_list_proxies` results with pre-purchase inventory. If the proxy already exists, do not repeat the purchase. If the same authorized purchase needs a retry, reuse the original `clientRequestId` and arguments.

## Verify the region and proxy separately

1. Device country is not a proxy assignment. If country matters, verify the device ID appears in the `list_devices` result filtered by `country: "DE"`, paging as needed. `get_device` does not expose country, proxy, locale or time zone.
2. If available, use `connect_list_proxies({country: "de"})` to find an existing suitable Connect proxy. If none is suitable, follow the `account-and-billing` purchase approval rules; do not buy one per phone by default. Set a distinct `clientRequestId` for each approved purchase before the first buy call, and reuse it only to retry that same purchase. Without an explicit ID, identical buys in the same time window can collapse into one. Where exposed, call `connect_buy_proxy({country: "de", type: approvedType, clientRequestId})`. Use lowercase country codes for list and buy, and pass the approved type explicitly: `residential`, `dedicated_residential`, or `mobile`.
3. Where exposed, use `configure_device_proxy_connect({deviceId, connectProxyId, proxyName})` to attach the intended proxy, setting `proxyName` to a distinct connection label. Smart IP defaults to on: it aligns location, time zone, locale and carrier with the proxy region. Use `smartIp: false` only when device settings should stay unchanged. For authenticated SOCKS5 or missing MCP proxy controls, send the user to [Devices](https://cloud.mobilerun.ai/devices) → **Manage device** → **Network** → **Proxy**.
4. Call `configure_device_get_proxy_status({deviceId})` after connecting, including after a timeout. Verify `connected` and match the returned name to the label you set. If connected to the expected proxy, do not reconnect. Without a matching label, `connected: true` only proves that a proxy is connected, not which one. The label does not prove exit location. If ambiguous, check again with backoff or ask the user to verify in Cloud. Use `configure_device_get_location`, `configure_device_get_language` and `configure_device_get_timezone` with `deviceId` where exposed for requirements that need those checks. Report anything you could not verify.

## Tasks and lagging status

- Follow `mobile-tasks` for bounded task instructions. Submit `run_task` once per device and record the returned task ID. On an uncertain submission, inspect device-scoped `list_tasks({deviceId})` and check matching task IDs with `get_task_status({taskId})`; do not resubmit while the first attempt could exist.
- Expect `queued` and `created` before execution. They may reflect limited concurrency; status alone does not establish why a task is waiting. Poll existing IDs in rounds with increasing intervals (for example 5, 10, then 20 seconds, capped at 30), within the host's time budget. Hold the next batch if tasks are piling up. Stop polling on `paused` and surface it to the user. Do not equate observed app changes or agent output with a terminal status; status may lag. At `completed`, `failed` or `cancelled`, fetch `get_task_summary({taskId})` if exposed. If polling ends first, report the last verified status and ID.
- A missing or null `streamUrl` is not proof the task or phone failed. For visual inspection, use the exposed device viewer if available (`open_device_stream({deviceId})`). Otherwise send the user to [Devices](https://cloud.mobilerun.ai/devices) to open the phone there. If a link fails or the phone is missing, have the user check [Account center → Workspace](https://cloud.mobilerun.ai/devices?account=workspace) → **Active workspace** / **Switch workspace** before trying it again.

## Cleanup and handoff

Offer `manage_device_stop({deviceId})` for supported per-minute phones or `terminate_device({deviceId})` only after explicit approval for irreversible deletion. Use `connect_cancel_proxy({proxyId})` only if exposed and authorized for that proxy. Verify the resulting state instead of reporting a request as complete. Do not remove resources the user supplied. If a tool is absent, returns 403 or says the action is unsupported, use the Cloud dashboard reference in the `account-and-billing` skill for the exact stop, delete or cancel controls.

Keep one row per device, proxy or task created for the run. Link related IDs in the table. Include uncertain writes even if they did not return an ID. Do not include credentials or stream tokens.

| Resource | Name or ID | Related IDs | Last verified state | Billing or next action |
| --- | --- | --- | --- | --- |
| Phone | device ID | proxy ID, task ID | Ready, stop requested, stopped, or terminated | Runs on minutes, subscription remains active, or billing unverified |
| Proxy | proxy ID | device ID | Connected, cancelled, or cancellation unverified | Cancel in Cloud if still billed and not needed |
| Task | task ID | device ID | Actual status and brief result | Continue polling if unresolved |

If the user declines cleanup or it cannot be verified, give them the relevant Cloud controls from `account-and-billing` and call out ongoing charges: running per-minute phones keep using minutes; uncancelled subscriptions keep billing on their own schedule. A scheduled cancellation is not an immediate stop.
