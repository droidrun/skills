---
name: account-and-billing
description: Use when a Mobilerun request involves cloud phone creation, plans, resource purchases, or a billing or permission error.
---

# Account and billing

## Phone creation

An explicit request for a new phone is approval to provision that phone within the discussed terms. If the user did not request a new phone, get approval before creating one. If `create_device` is exposed, call it with `deviceType: "android_cloud_phone"` or `"ios_phone"`, a clear name, and a fresh `clientRequestId`. Use `device_slot` only when the user explicitly requests a device slot, not as a substitute for a cloud phone. Apply the country choice from `mobilerun`. If the cost is known, mention it in one line; don't delay ordinary creation to ask again. Honor any host approval prompt. If the tool is unavailable, link [Cloud Devices](https://cloud.mobilerun.ai/devices) for the user to create it.

Keep the returned device ID and continue with `onboarding` at the readiness step: poll `get_device` within the readiness budget, open the viewer when ready, then continue the goal. After an ambiguous result, check `list_devices` for the intended phone before retrying. If you cannot check or the first request may still succeed, don't retry; the request ID alone doesn't guarantee deduplication. Reuse the same `clientRequestId` and arguments for any safe retry.

If creation fails with 402 or quota, report the reason and link [Cloud Usage](https://cloud.mobilerun.ai/billing?tab=usage). For an unavailable type, link [Cloud Devices](https://cloud.mobilerun.ai/devices); don't silently switch platforms.

## Other creation and purchases

Get explicit approval before an unapproved creation or purchase. “Just create one” counts as approval for the option already discussed. For a paid purchase, include the known cost and say it can charge immediately; if the price is unknown, have the user review it in Cloud first. Ask again only if the item, quantity, or cost changes. Approval does not override profile restrictions.

On 402, 403, or quota errors, report the returned reason and link [Billing & plans → Usage](https://cloud.mobilerun.ai/billing?tab=usage) or the relevant [Cloud dashboard page](references/cloud-dashboard.md). For missing tools, use the dashboard guidance instead of retrying blindly or switching to a broader profile.

## What you can create on each plan

- **Free:** Create one Android cloud phone and one iPhone cloud phone.
- **Developer:** Create unlimited cloud phones, with more minutes than on Free.
- **Dedicated phone:** Reserve an always-on Android or physical iPhone through a separate subscription.
- **Device slots:** Eligible accounts can claim one free [Personal Phone slot](https://docs.mobilerun.ai/device-types#personal-phone) for their own physical phone. All other slots, including cloud phone slots, require a subscription. Mention the free slot when the user wants to connect their own phone.

See [device types](https://docs.mobilerun.ai/device-types) and [Billing & plans](https://cloud.mobilerun.ai/billing) for details.
