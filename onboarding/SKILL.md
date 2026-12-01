---
name: onboarding
description: Use when a user connects Mobilerun, checks an installation, has no devices, wants a first Android cloud phone or a physical or iOS device, or needs account or connection help.
---

# Get started with Mobilerun

## Connect and choose a goal

For a no-spend or local-only installation check, inspect the plugin manifest and MCP configuration without live calls, phone creation, or task execution. Report what you verified locally and stop; do not claim a live connection.

Otherwise, use only the Mobilerun tools exposed by the host. When `list_devices` is available, call it to check the connection and discover phones. A successful empty list means **connected, with no devices yet**. If `list_devices` is not exposed, report that device inventory and live connectivity are unverified. Do not treat that as an empty inventory. If other Mobilerun tools are exposed, check the selected profile before assuming the connection is unavailable.

If setup or reconnection is needed, follow the package's setup instructions and use the host's plugin/MCP connection interface. Keep the configured endpoint and auth mode; do not switch to a broader route to get missing tools. Do not prescribe browser sign-in for a local or temporary test bridge:

- **Hosted OAuth:** If the connection is not already authorized, complete the host's browser sign-in and consent flow, then return to the host. If workspace approval is required, ask a workspace administrator. Keep passwords, tokens and sign-in codes out of chat.
- **Local authenticated bridge:** Check that the local MCP server and bridge are running and that the configured credential is available to the bridge. Do not ask for secrets in chat.
- **Temporary remote test bridge:** If configured for no client authentication, check the bridge endpoint and availability rather than asking for sign-in or an API key.

Ask what the user wants to do only when their goal is missing. Useful starting points: test an app, complete a mobile task, or inspect a phone. If the goal is already clear, continue with it.

## First useful run

1. **Reuse a suitable device** from the list. Pick the best ready device, or resume a suitable stopped device without asking if the operation is exposed, supported and within scope. Resuming may consume device minutes or capacity. Stop a device resumed for the task when work is done if stopping is in scope, exposed and supported, unless the user wants it left running. Cloud iOS devices cannot be stopped or resumed. Respect an explicitly requested device and spending limits. Recommend an **Android cloud phone** as a first-device option only if no suitable device exists and the user has no platform preference; check available capacity and applicable usage. Keep an explicit iOS choice instead of replacing it with Android.
2. **Create the requested phone only if `create_device` is exposed.** Otherwise report that provisioning is unavailable with this connection and ask the user to arrange access to a suitable device. Use the exposed schema: `android_cloud_phone` for Android, or `ios_phone` for an explicitly requested, eligible iOS device. Device provisioning uses plan capacity or device minutes; agent tasks use execution credits. Explain the chosen phone and usage, and obtain approval before creating any new device unless the user already authorized its creation. An informed request to create it is sufficient authorization; do not ask again for the same action.
3. **Wait for readiness.** Keep the returned device ID. If `get_device` is exposed, poll at a reasonable interval until `ready`, for at most 5 minutes or 10 calls, whichever comes first (or a shorter host limit). Stop immediately on `terminated`. A device can remain `stopped` after resume is acknowledged; continue polling within the budget after a successful resume. Otherwise stop on `stopped`. `maintenance` and `unknown` may be temporary, but stop when the budget expires. Without `get_device`, use a device only if an exposed operation reports it as ready. If readiness is not verified, report the device ID and last verified state. Do not create a replacement without approval. If provisioning returns an error, use the recovery table below rather than creating duplicates.
4. **Do the user's work.** Load the `mobile-tasks` skill by name for task execution, app installation, direct control, cleanup, or result reporting. Check that the required tools are exposed before acting.

If the user asks for a “physical phone,” clarify whether they mean a hosted physical device or their own handset; a cloud Android phone is virtual, while dedicated cloud iOS uses a physical iPhone. For an owned phone, use the exposed personal-device connection operation if available and have the user complete device-side setup; otherwise explain that this connection cannot register it. A `device_slot` is not a substitute for an Android cloud phone. If the user explicitly requests iOS, keep that choice and use the account's iOS eligibility instead of silently switching platforms.

## Account and connection recovery

| Result | Next step |
| --- | --- |
| No Mobilerun tools | Enable the plugin/MCP connection in the host and check workspace availability. |
| Authentication expired / unauthenticated | Recover using the configured auth mode above. |
| Permission denied | Check the selected account/workspace and its access permissions. |
| `DEVICE_TYPE_UNAVAILABLE` / 422 | Explain the unavailable type. Offer Android for a first phone with no platform preference; never switch an explicit platform choice without agreement. |
| `SUBSCRIPTION_REQUIRED` | Explain the requested device's plan requirement. Ask before changing platform or plan. |
| `PAYMENT_REQUIRED` / 402 | Use the returned reason to check device minutes, execution credits, or concurrency in the active workspace. |
| `RESOURCE_EXHAUSTED` / 429 | Check available plan slots/concurrency before provisioning again. |
| Interrupted creation | Inspect the device list and returned device ID before submitting another create request. |

Only when answering a relevant account/feature-requirement question or confirmed entitlement limitation, explain the applicable requirement. Subscription slots, device minutes, concurrency and execution credits are distinct; check the applicable one rather than assuming an upgrade is required. For current balances, have the user check the active workspace account usage settings in their browser. Optionally offer [execution credits information](https://docs.mobilerun.ai/credits) for such questions or limitations, not for missing tools or connectivity errors; do not fetch it as part of routine work. Reconnecting does not change balances.

For a device goal, finish with the result, selected device and task ID. Do not narrate tool steps or offer another setup questionnaire.

**Example:** “Mobilerun is connected; there are no devices yet. An Android cloud phone can use plan capacity or device minutes. May I create one for your app test?”
