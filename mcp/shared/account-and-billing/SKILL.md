---
name: account-and-billing
description: Use when a Mobilerun request involves cloud phone creation, bringing a personal phone, existing account entitlements, or a billing or permission error.
---

# Account and billing

## Phone creation

Propose `minute` unless the user asked for a subscription slot. Before provisioning, confirm that the user wants the new phone with the selected billing. If they already confirmed both, do not ask again. `create_device` requires one of these `billing` values:

- `billing: "minute"` uses the workspace's existing phone credit balance. Usage is metered per minute, not free.
- `billing: "subscription"` fills an available slot on the workspace's existing subscription.

Check the exposed `create_device` schema before calling it. If the tool is unavailable or its schema lacks either `billing` or `confirm`, stop and tell the user that this connection cannot provision with explicit billing, then link [Cloud Devices](https://cloud.mobilerun.ai/devices). If the tool rejects either field as unsupported, use the same fallback. Do not drop either field and retry: older servers can choose billing automatically.

Call `create_device` once with `deviceType: "android_cloud_phone"` or `"ios_phone"`, the confirmed `billing`, a clear name, a fresh `clientRequestId`, and `confirm: true`. Honor any host approval prompt. Apply the country choice from `mobilerun`. To connect a personal phone, see **Device slots** below instead.

Keep the returned device ID and continue with `onboarding` at the readiness step: poll `get_device` within the readiness budget, open the viewer when ready, then continue the goal. After an ambiguous result, check `list_devices` for the intended phone before retrying. If you cannot check or the first request may still succeed, don't retry; the request ID alone doesn't guarantee deduplication. Reuse the same `clientRequestId` and arguments for any safe retry.

Never switch billing automatically. If subscription provisioning fails with `PAYMENT_REQUIRED` or `RESOURCE_EXHAUSTED`, report the reason and ask whether to use the existing phone credit balance instead. Use a new `clientRequestId` only after the user confirms that change. For other billing or quota errors, explain the blocker; for an unavailable type, don't silently switch platforms.

## Account and entitlement limits

The user manages billing, plans, purchases, and top-ups in the [Mobilerun Cloud dashboard](https://cloud.mobilerun.ai). Do not buy, rent, subscribe, upgrade, top up, or start checkout on the user's behalf. Use existing entitlements, such as a device, number, or proxy the workspace already has. Check tool availability and respect profile restrictions even if the user approves an action.

On 402, 403, or quota errors, report the returned reason and what the current entitlement allows, if verified. See [Cloud dashboard recovery](references/cloud-dashboard.md). For missing tools, use that guidance instead of retrying blindly or switching to a broader profile.

## Device slots

Eligible accounts include one [Personal Phone slot](https://docs.mobilerun.ai/device-types#personal-phone) for the user's own physical phone. When the user wants to bring their own phone, link the [Android guide](https://docs.mobilerun.ai/guides/connect-android) or the [iPhone guide](https://docs.mobilerun.ai/guides/connect-iphone). Do not assume the account has an available slot.
