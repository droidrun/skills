# Mobilerun Cloud fallback

Give the user the relevant link, exact controls, resource IDs, and the last verified state. The user or an admin performs the action in Cloud; do not use a different interface to bypass MCP restrictions.

## Billing and recovery

Billing, plans, purchases, and top-ups are managed by the user in the [Mobilerun Cloud dashboard](https://cloud.mobilerun.ai). Do not buy or top up on their behalf or link to a purchase flow.

| Situation | Next step for the user |
| --- | --- |
| 402 `MINUTE_BALANCE_EXHAUSTED` | The user or a billing admin can review **Phone credits** in [Cloud Usage](https://cloud.mobilerun.ai/billing?tab=usage). Pause provisioning until resolved. |
| Review the plan or bill | The user can review their account in the [Cloud dashboard](https://cloud.mobilerun.ai). |
| 403 or quota error | Report the returned reason and link [Billing & plans → Usage](https://cloud.mobilerun.ai/billing?tab=usage) or the relevant Cloud page below. Do not retry with broader credentials. |
| Stop or delete an eligible phone | In [Devices](https://cloud.mobilerun.ai/devices), choose **View as Table** if needed, find the row, and open its actions menu → **Stop device** or **Delete device** when offered. Deletion is irreversible. Subscription phones and Cloud iOS do not support stop. |
| Cancel a device subscription | In [Devices](https://cloud.mobilerun.ai/devices), find the row → **Manage device** → **Billing** → **Cancel subscription** → select the subscription → **Remove device** and review the confirmation. Ask a billing admin if unavailable. Report a scheduled cancellation as scheduled, not as immediate removal. |
| Cancel a billed Connect proxy | In [Proxies](https://cloud.mobilerun.ai/proxies), open the proxy row's actions menu → **Cancel proxy** and review the confirmation. Disconnecting a phone from a proxy or deleting a saved configuration is not cancellation. |
