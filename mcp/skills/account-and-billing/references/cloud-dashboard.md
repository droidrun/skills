# Mobilerun Cloud fallback

Give the user the relevant link, exact controls, resource IDs, and the last verified state. The user or an admin performs the action in Cloud; do not use a different interface to bypass MCP restrictions.

## Purchases and recovery

For proxy prices or purchases, send the user to [Proxies](https://cloud.mobilerun.ai/proxies) → **Buy proxy** or to **Billing & plans** → [Add-ons](https://cloud.mobilerun.ai/billing?tab=add-ons) for device add-ons. Follow the purchase approval rule in `account-and-billing`.

For `numbers_create`, use `billingPreference: "included_only"` when no rental charge is authorized; it fails if included capacity is exhausted. `billingPreference: "included"` can fall back to paid rent. Some profiles enforce included-only capacity. If renting is unavailable through MCP, direct the user to [Phone numbers](https://cloud.mobilerun.ai/numbers) → **New** → **Rent phone number**, if offered.

| Situation | Next step for the user |
| --- | --- |
| 402 `MINUTE_BALANCE_EXHAUSTED` | In **Billing & plans** → [Usage](https://cloud.mobilerun.ai/billing?tab=usage), check **Phone credits**. Ask a billing admin to review the balance and limits or use [Add-ons](https://cloud.mobilerun.ai/billing?tab=add-ons) → **Top up** → **Phone credits**. Pause provisioning until resolved; don't top up or change billing modes for the user. |
| Review the plan or bill | Open [Billing & plans](https://cloud.mobilerun.ai/billing) → **Plans** for plan details, **Usage** for balance and consumption, or **Invoices & payment method** for the billing portal. |
| 403 or quota error | Report the returned reason and link [Billing & plans → Usage](https://cloud.mobilerun.ai/billing?tab=usage) or the relevant Cloud page below. Do not retry with broader credentials. |
| Stop or delete an eligible phone | In [Devices](https://cloud.mobilerun.ai/devices), choose **View as Table** if needed, find the row, and open its actions menu → **Stop device** or **Delete device** when offered. Deletion is irreversible. Subscription phones and Cloud iOS do not support stop. |
| Cancel a device subscription | In [Devices](https://cloud.mobilerun.ai/devices), find the row → **Manage device** → **Billing** → **Cancel subscription** → select the subscription → **Remove device** and review the confirmation. Ask a billing admin if unavailable. If it is included in the plan rather than a separate subscription, review **Billing & plans** → **Plans**. Report a scheduled cancellation as scheduled, not as immediate removal. |
| Cancel a billed Connect proxy | In [Proxies](https://cloud.mobilerun.ai/proxies), open the proxy row's actions menu → **Cancel proxy** and review the confirmation. Disconnecting a phone from a proxy or deleting a saved configuration is not cancellation. |
