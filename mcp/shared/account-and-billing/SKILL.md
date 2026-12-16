---
name: account-and-billing
description: Use when a Mobilerun request involves cloud phone creation, bringing a personal phone, existing account entitlements, or a billing or permission error.
---

# Account and billing

## Phone creation

`create_device` requires `billing` to select how the phone is provisioned on the user's existing account:

- `billing: "minute"` selects usage-based billing.
- `billing: "subscription"` uses an existing subscription slot.

Propose `minute` unless the user asked for a subscription slot. Before provisioning, confirm that the user wants the new phone with the selected billing. For `minute`, ask “Should I create it with minute billing?” If the user already confirmed both, do not ask again.

Check the exposed `create_device` schema before calling it. If the tool is unavailable or its schema lacks either `billing` or `confirm`, stop and tell the user that this connection cannot provision with explicit billing, then link [Cloud Devices](https://cloud.mobilerun.ai/devices). If the tool rejects either field as unsupported, use the same fallback. Do not drop either field and retry: older servers can choose billing automatically.

Call `create_device` once with `deviceType: "android_cloud_phone"` or `"ios_phone"`, the confirmed `billing`, a clear name, a fresh `clientRequestId`, and `confirm: true`. Honor any host approval prompt. Apply the country choice from `mobilerun`. To connect a personal phone, see **Device slots** below instead.

Keep the returned device ID and continue with `onboarding` at the readiness step: poll `get_device` within the readiness budget, open the viewer when ready, then continue the goal. After an ambiguous result, check `list_devices` for the intended phone before retrying. If you cannot check or the first request may still succeed, don't retry; the request ID alone doesn't guarantee deduplication. Reuse the same `clientRequestId` and arguments for any safe retry.

Never switch billing automatically. On `PAYMENT_REQUIRED` or `RESOURCE_EXHAUSTED`, report the returned reason and link the [Cloud dashboard](https://cloud.mobilerun.ai). If `subscription` provisioning fails with `PAYMENT_REQUIRED` or `RESOURCE_EXHAUSTED`, ask whether to use minute billing instead. Use a new `clientRequestId` only after the user confirms that change. For other billing or quota errors, explain the blocker; for an unavailable type, don't silently switch platforms.

## Account and entitlement limits

The user manages account and billing settings in the [Mobilerun Cloud dashboard](https://cloud.mobilerun.ai). Follow `onboarding` for workspace connection and switching guidance. Do not buy, rent, start a subscription, change plans, top up, or start checkout on the user's behalf. Use existing entitlements, such as a device, number, or proxy the workspace already has. Check tool availability and respect profile restrictions even if the user approves an action.

On 402, 403, or quota errors, report the returned reason and what the current entitlement allows, if verified. See [Cloud dashboard recovery](references/cloud-dashboard.md). For missing tools, use that guidance instead of retrying blindly or switching to a broader profile.

## Device slots

When the user wants to connect a [Personal Phone](https://docs.mobilerun.ai/device-types#personal-phone), link the [Android guide](https://docs.mobilerun.ai/guides/connect-android) or the [iPhone guide](https://docs.mobilerun.ai/guides/connect-iphone). Do not assume the account has an available slot.
