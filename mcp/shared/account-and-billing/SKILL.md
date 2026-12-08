---
name: account-and-billing
description: Use when a Mobilerun request involves cloud phone creation, bringing their own phone, plans, resource purchases, or a billing or permission error.
---

# Account and billing

## Phone creation

An explicit request for a new phone is approval to provision that phone within the discussed terms. If the user did not request a new phone, get approval before creating one. Use `create_device` with a required `billing` value:

- `billing: "minute"` creates a pay-as-you-go phone billed per minute. Use it by default.
- `billing: "subscription"` uses a free slot on the workspace's existing subscription. Use it only when the user asks for a subscription phone. It never buys or upgrades a plan. If it fails with `PAYMENT_REQUIRED` or `RESOURCE_EXHAUSTED`, report the error and ask before creating the phone with `billing: "minute"` and a new `clientRequestId`.

Call `create_device` with `deviceType: "android_cloud_phone"` or `"ios_phone"`, the chosen `billing`, a clear name, a fresh `clientRequestId`, and `confirm: true` once you have the approval above. Without `confirm: true`, the tool returns the billing warning and creates nothing. Neither billing option connects a phone the user brings themselves; for that, see **Device slots** below. Apply the country choice from `mobilerun`. If the cost is known, mention it in one line; don't delay ordinary creation to ask again. Honor any host approval prompt. If the tool is unavailable, link [Cloud Devices](https://cloud.mobilerun.ai/devices) for the user to create it.

Keep the returned device ID and continue with `onboarding` at the readiness step: poll `get_device` within the readiness budget, open the viewer when ready, then continue the goal. After an ambiguous result, check `list_devices` for the intended phone before retrying. If you cannot check or the first request may still succeed, don't retry; the request ID alone doesn't guarantee deduplication. Reuse the same `clientRequestId` and arguments for any safe retry.

If creation fails with 402 or quota, report the reason and link [Cloud Usage](https://cloud.mobilerun.ai/billing?tab=usage). For an unavailable type, link [Cloud Devices](https://cloud.mobilerun.ai/devices); don't silently switch platforms.

## Other creation and purchases

Get explicit approval before an unapproved creation or purchase. “Just create one” counts as approval for the option already discussed. For a paid purchase, include the known cost and say it can charge immediately; if the price is unknown, have the user review it in Cloud first. Ask again only if the item, quantity, or cost changes. Approval does not override profile restrictions.

On 402, 403, or quota errors, report the returned reason and link [Billing & plans → Usage](https://cloud.mobilerun.ai/billing?tab=usage) or the relevant [Cloud dashboard page](references/cloud-dashboard.md). For missing tools, use the dashboard guidance instead of retrying blindly or switching to a broader profile.

## What you can create on each plan

- **Free:** Create one Android cloud phone and one iPhone cloud phone.
- **Developer:** Create unlimited cloud phones, with more minutes than on Free.
- **Dedicated phone:** Reserve an always-on Android or physical iPhone through a separate subscription.
- **Device slots:** Eligible accounts can claim one free [Personal Phone slot](https://docs.mobilerun.ai/device-types#personal-phone) for their own physical phone. All other slots, including cloud phone slots, require a subscription. When the user wants to bring their own phone, mention the free slot and link the [Android guide](https://docs.mobilerun.ai/guides/connect-android) or the [iPhone guide](https://docs.mobilerun.ai/guides/connect-iphone).

See [device types](https://docs.mobilerun.ai/device-types) and [Billing & plans](https://cloud.mobilerun.ai/billing) for details.
