---
name: onboarding
description: Use when handling the first Mobilerun request in a conversation, checking an installation or connection, finding devices, setting up a first Android or iOS phone, or bringing their own phone (connecting a personal Android or iPhone).
---

# Get started with Mobilerun

Use the `mobilerun` skill for capability routing. Follow this setup when the request calls for it; do not restart it if already done for this chat.

## Connect and choose a goal

For a no-spend or local-only installation check, inspect the plugin manifest and MCP configuration without live calls, phone creation, or task execution. Report what you verified locally and stop; do not claim a live connection.

Answer docs or how-to questions directly without device inventory. Only when the request needs a device (for example, to run a task, check phones, or create one), discover and call `list_devices` if exposed. MCP tools may be deferred. If `list_devices` is not loaded, use the host's tool search: search for `list_devices`, then `Mobilerun` if needed. A successful empty list means **connected**, with no devices returned.

If discovery finds nothing or the host has no discovery mechanism, report that device inventory and live connectivity are unverified. Suggest checking that the Mobilerun connection is enabled; do not assume it is down. If the call fails, report the actual error and give one relevant recovery step. Keep the configured endpoint and auth mode; never ask for secrets in chat.

This connection is tied to one workspace. If connected through the Mobilerun plugin, uninstall and reinstall it to switch workspaces; there is no in-plugin switch. If asked which workspace is active and no tool reports its name, say so; do not guess the workspace name from device names.

If setup or reconnection is needed, follow the package's setup instructions. Do not prescribe browser sign-in for a local or remote bridge unless its configured auth requires it:

- **Hosted OAuth:** Use the host's browser sign-in and consent flow, then return to the host. If approval is required, ask an administrator.
- **Local authenticated bridge:** Check that the local MCP server and bridge are running and that the configured credential is available to the bridge. Do not ask for secrets in chat.
- **Remote bridge without client authentication:** Check the bridge endpoint and availability rather than asking for sign-in or an API key.

Ask what the user wants to do only when their goal is missing. Useful starting points: test an app, complete a mobile task, or inspect a phone. If the goal is already clear, continue with it.

## First useful run

For requests that don't need a phone, skip selection, provisioning, and the viewer. If a device isn't available with the user's current entitlement, explain the limitation without assuming what the account supports.

1. **Reuse a suitable device** unless the user asks for a new one. Use the user-named device first. Otherwise, check all pages of `list_devices` when available: if exactly one suitable ready device exists, use it and say which; if several suitable ready devices exist, list them briefly and ask the user which to use. Never pick one on the user's behalf. If no ready device is suitable but stopped devices are available, ask which to resume; resume the selected device only if exposed, supported and within scope. Resuming may consume device minutes or capacity. Stop a device resumed for the task when work is done if stopping is in scope, exposed and supported, unless the user wants it left running. Cloud iOS devices cannot be stopped or resumed. Respect usage limits. If no suitable device exists and there is no platform preference, suggest Android. Keep an explicit iOS choice.
2. **If a new phone is needed**, follow **Phone creation** in `account-and-billing`. Confirm both provisioning and the selected billing before calling `create_device`; do not ask again if the user already confirmed both. Continue once you have the device ID.
3. **Wait for readiness.** Keep the device ID and follow **Wait for readiness** in the `mobile-tasks` device-controls reference. Do not create a replacement without approval.
4. **Open the viewer yourself.** When the phone is ready, call `open_device_stream({deviceId})` before the first task or direct action if exposed and not already open. Open it at most once per device per chat unless the user asks to reopen it. On a device switch, apply this step to the new device without reopening a viewer already opened in this chat. If the tool is missing or the viewer is unavailable, do not loop; offer [Devices → View stream](https://cloud.mobilerun.ai/devices) when the user needs it.
5. **Do the user's work.** Load the `mobile-tasks` skill for on-device goals. Continue without a setup questionnaire when the goal is clear.

If the user explicitly requests iOS, keep that choice and use the account's iOS eligibility instead of silently switching platforms.

## Bring your own phone

Users can bring their own Android phone or iPhone (a Personal Phone) instead of a cloud phone. If the user asks for a “physical phone,” clarify whether they mean a hosted physical device or their own handset; a cloud Android phone is virtual, while dedicated cloud iOS uses a physical iPhone.

For their own phone, do not call `create_device`; it creates cloud phones. The user connects it themselves:

- **Android:** install the Portal app and follow the [Android guide](https://docs.mobilerun.ai/guides/connect-android).
- **iPhone:** follow the [iPhone guide](https://docs.mobilerun.ai/guides/connect-iphone).

Once connected, it appears in `list_devices`; select it using step 1 above, then continue from step 3. See **Device slots** in `account-and-billing` for Personal Phone eligibility.

## Account and connection recovery

| Result | Next step |
| --- | --- |
| Authentication expired / unauthenticated | Recover using the configured auth mode above. |
| Permission denied / 403, `PAYMENT_REQUIRED` / 402, or quota error | Follow the error guidance in `account-and-billing`. |
| `DEVICE_TYPE_UNAVAILABLE` / 422 | Explain the unavailable type. Offer Android for a first phone with no platform preference; never switch an explicit platform choice without agreement. |
| `SUBSCRIPTION_REQUIRED` | Explain why the current entitlement doesn't cover the requested device. Do not change plans or switch platforms automatically. |
| Interrupted creation | Follow the ambiguous-result guidance in `account-and-billing`. |

For uncertain features, limits, setup, or errors, follow **Look up Mobilerun docs** in `mobilerun`. Device provisioning and task execution have separate account limits. To verify current usage, direct the user to account usage settings. Reconnecting does not change account limits.

For a device goal, finish with the result, selected device and task ID. Do not narrate tool steps or offer another setup questionnaire.
