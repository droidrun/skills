---
name: onboarding
description: Use when handling the first Mobilerun request in a conversation, checking an installation or connection, finding devices, setting up a first Android or iOS phone, or bringing their own phone (connecting a personal Android or iPhone).
---

# Get started with Mobilerun

Use the `mobilerun` skill for capability routing. Follow this setup on the first request; do not restart it if already done for this chat.

## Connect and choose a goal

For a no-spend or local-only installation check, inspect the plugin manifest and MCP configuration without live calls, phone creation, or task execution. Report what you verified locally and stop; do not claim a live connection.

On the first live Mobilerun request in each chat, discover and call `list_devices` before answering. MCP tools may be deferred. If `list_devices` is not loaded, use the host's tool search: search for `list_devices`, then `Mobilerun` if needed. Call it when exposed. A successful empty list means **connected**, with no devices returned.

If discovery finds nothing or the host has no discovery mechanism, report that device inventory and live connectivity are unverified. Suggest checking that the Mobilerun connection is enabled; do not assume it is down. If the call fails, report the actual error and give one relevant recovery step. Keep the configured endpoint and auth mode; never ask for secrets in chat.

If setup or reconnection is needed, follow the package's setup instructions. Do not prescribe browser sign-in for a local or remote bridge unless its configured auth requires it:

- **Hosted OAuth:** Use the host's browser sign-in and consent flow, then return to the host. If approval is required, ask an administrator.
- **Local authenticated bridge:** Check that the local MCP server and bridge are running and that the configured credential is available to the bridge. Do not ask for secrets in chat.
- **Remote bridge without client authentication:** Check the bridge endpoint and availability rather than asking for sign-in or an API key.

Ask what the user wants to do only when their goal is missing. Useful starting points: test an app, complete a mobile task, or inspect a phone. If the goal is already clear, continue with it.

## First useful run

For requests that don't need a phone, skip selection, provisioning, and the viewer. If the user is new, use **What you can create on each plan** in `account-and-billing`. If their plan is unknown, explain the options without claiming to know their eligibility.

1. **Reuse a suitable device** from the list unless the user asks for a new one. Pick the best ready device, or resume a suitable stopped device without asking if the operation is exposed, supported and within scope. Resuming may consume device minutes or capacity. Stop a device resumed for the task when work is done if stopping is in scope, exposed and supported, unless the user wants it left running. Cloud iOS devices cannot be stopped or resumed. Respect an explicitly requested device and spending limits. If no suitable device exists and there is no platform preference, suggest Android. Keep an explicit iOS choice.
2. **If the user requested a new phone**, use the MCP creation flow in `account-and-billing` without asking again: `create_device` for a per-minute phone, or `create_device_subscription` for a slot on an existing subscription, both with `confirm: true`. If no phone is suitable and creation wasn't requested, ask once before creating. Continue once you have the device ID.
3. **Wait for readiness.** Keep the device ID and follow **Wait for readiness** in the `mobile-tasks` device-controls reference. Do not create a replacement without approval.
4. **Open the viewer yourself.** When the phone is ready, call `open_device_stream({deviceId})` before the first task or direct action if exposed and not already open. Open it at most once per device per chat unless the user asks to reopen it. On a device switch, apply this step to the new device without reopening a viewer already opened in this chat. If the tool is missing or the viewer is unavailable, do not loop; offer [Devices → View stream](https://cloud.mobilerun.ai/devices) when the user needs it.
5. **Do the user's work.** Load the `mobile-tasks` skill for on-device goals. Continue without a setup questionnaire when the goal is clear.

If the user explicitly requests iOS, keep that choice and use the account's iOS eligibility instead of silently switching platforms.

## Bring your own phone

Users can bring their own Android phone or iPhone (a Personal Phone) instead of a cloud phone. If the user asks for a “physical phone,” clarify whether they mean a hosted physical device or their own handset; a cloud Android phone is virtual, while dedicated cloud iOS uses a physical iPhone.

For their own phone, do not call `create_device` or `create_device_subscription`; both create cloud phones. The user connects it themselves:

- **Android:** install the Portal app and follow the [Android guide](https://docs.mobilerun.ai/guides/connect-android).
- **iPhone:** follow the [iPhone guide](https://docs.mobilerun.ai/guides/connect-iphone).

Once connected, it appears in `list_devices`; continue from step 3 above. Mention the free Personal Phone slot from **Device slots** in `account-and-billing`.

## Account and connection recovery

| Result | Next step |
| --- | --- |
| Authentication expired / unauthenticated | Recover using the configured auth mode above. |
| Permission denied / 403, `PAYMENT_REQUIRED` / 402, or quota error | Follow the error guidance in `account-and-billing`. |
| `DEVICE_TYPE_UNAVAILABLE` / 422 | Explain the unavailable type. Offer Android for a first phone with no platform preference; never switch an explicit platform choice without agreement. |
| `SUBSCRIPTION_REQUIRED` | Explain the requested device's plan requirement. Ask before changing platform or plan. |
| Interrupted creation | Follow the ambiguous-result guidance in `account-and-billing`. |

For uncertain features, limits, plans, setup, or errors, follow **Look up Mobilerun docs** in `mobilerun`. Subscription slots, device minutes, concurrency, and execution credits are distinct; don't assume an upgrade is required. For current balances, have the user check account usage settings. Reconnecting does not change balances.

For a device goal, finish with the result, selected device and task ID. Do not narrate tool steps or offer another setup questionnaire.
