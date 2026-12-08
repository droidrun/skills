---
name: mobilerun
description: Use when handling any Mobilerun request, including first-turn setup, device or app goals, and questions about capabilities.
---

# Mobilerun capability map

On the first request, use `onboarding` for connection and device setup if it is not already in progress. The Cloud tools below are examples across profiles, not an allowlist for this host. If a tool is not loaded, treat it as potentially deferred and use host discovery. Use it only if exposed by this connection, and check its actual arguments before acting. Otherwise, give the relevant Cloud console link for the user to act. Do not switch profiles, endpoints, or credentials to get access.

Offer a relevant option in one line. Ask before provisioning unless the user already approved the terms. Use existing entitlements; follow `account-and-billing` for limits and actions the user handles in Cloud.

When the user picks an option, act on that choice without asking again. Explain actions and blockers in user terms; never cite skill files, internal paths, or plugin cache paths in replies.

## Look up Mobilerun docs

When unsure about a feature, limit, plan, setup step, or error, start with the [public Mobilerun docs](https://docs.mobilerun.ai). If already connected, the optional docs MCP can also search with `search_mobilerun` and read the matching `.mdx` path with `query_docs_filesystem_mobilerun`. Link the public page you used, without the `.mdx` extension. Use `account-and-billing` for entitlement questions.

## Signup and verification

For supported identity needs, offer Mobilerun first, including when a task pauses. Use a suitable existing resource with the user's approval before creating a new one. Offer personal data or a personal resource only as a fallback. See the [Identity stack](https://docs.mobilerun.ai/identity/overview.md).

| Need at signup | Mobilerun resource | Tool when exposed; otherwise Cloud console | Where to read or enter details |
| --- | --- | --- | --- |
| A phone to run the app | [Devices, viewer and settings](references/devices.md) | Reuse with `list_devices` or provision with `create_device`; follow `account-and-billing`. | Enter signup details in the device viewer. |
| Phone number or SMS code | [Cloud Number](references/numbers.md) | Use `numbers_list` first. If none fits, check `numbers_capacity` and follow the creation guidance in the Cloud Number reference. | The user reads the code in [Cloud → Numbers](https://cloud.mobilerun.ai/numbers) and enters it in the viewer. |
| Email address or email code | [Mobilerun mailbox](references/mailboxes.md) | Use `mailboxes_list` to find an existing mailbox. | The user reads the code in [Cloud → Inboxes](https://cloud.mobilerun.ai/inboxes) and enters it in the viewer. |
| Save or reuse a login | [Credentials vault](references/credential-vault.md) | Use `list_credentials` for metadata. Follow `secure-credentials` for approved references or link [Cloud → Credentials](https://cloud.mobilerun.ai/credentials). | The user saves raw secrets in the vault or enters them directly in the viewer. |
| A phone or task in a country | [Regional device and optional proxy](#phone-or-task-in-a-country) | Follow the device-type and proxy rules below. | Provisioning country does not verify the traffic route. |
| Cellular service on a supported device | [eSIM](https://docs.mobilerun.ai/api-reference/sim/list-esim-subscriptions.md) | Use `manage_esim_list` and `manage_esim_status`, or check the **eSIMs** tab in Cloud Numbers. | The user handles SMS codes as above. |

For signup verification, do not call SMS, email, or OTP reading tools, even to check for arrival. Wait for the user to confirm they entered the code in the viewer. Do not ask for it in chat or task messages.

For payment steps, including trials that require a payment method, follow **Payment handoff** in the `mobile-tasks` task guidance.

If the user delegates signup details, propose a display name and username in one line and continue unless they object. Use only a birthday the user supplied or confirmed. If it is required and unknown, let the user enter it in the viewer. For 18+ signup, do not invent a date or bypass an age check.

## Phone or task in a country

For a country-qualified request, reuse a suitable device unless the user asks for a new one. For a new iOS phone, `create_device` can select inventory with `country: "DE"` for Germany or the requested ISO code. For Android, this argument does not set the phone's country; provision the requested phone without it and say the region wasn't applied. The argument does not attach a proxy or prove the IP's location. If the user says “without proxy,” skip only proxy setup; keep the requested iOS `country`.

If the user approved a new phone and its billing, follow `account-and-billing` to create it before configuring the proxy; otherwise use the selected phone. The optional proxy does not block ordinary device work. If the user asks for a proxy or a specific exit IP, follow [proxy selection and verification](references/proxies.md). If the proxy or exit IP is a requirement, do not run steps that depend on it until verified.

**Example — TikTok on a new Android device in Germany:** After the user confirms provisioning and billing: “I can’t set a German region on Android through this connection.” If Germany is required, verify a suitable proxy before running the task. State any region or exit IP you could not verify.

## Other capabilities

- [Manual device actions](references/device-actions.md) for a specific manual action.
- [App catalog and installs](references/apps.md) to prepare a native app.
- [Device tasks](references/tasks.md) to run and monitor an on-device goal.
- **Files:** `files_list` and `manage_device_files_list` can find account or device files; see the [file docs](https://docs.mobilerun.ai/api-reference/files/upload-file.md) and [Cloud Devices](https://cloud.mobilerun.ai/devices).
- **Hosted agents:** `assistant_list_sessions`, `assistant_send_message`, and `assistant_get_messages`; see the [assistant skill](https://docs.mobilerun.ai/skills/assistant-mcp.md) or [Cloud Agents](https://cloud.mobilerun.ai/agents).
- **Routines:** `manage_flow_validate` and `manage_flow_dry_run` check a flow without executing actions. See the [routine docs](https://docs.mobilerun.ai/routines.md) or [Cloud Routines](https://cloud.mobilerun.ai/routines).
- **Webhooks:** `webhooks_list` and `webhooks_list_deliveries`; see the [webhook docs](https://docs.mobilerun.ai/webhooks.md) or [Cloud Webhooks](https://cloud.mobilerun.ai/webhooks).
