# Mobilerun Cloud fallback

Give the user the relevant link, exact controls, resource IDs, and the last verified state. The user or a workspace admin performs the action in Cloud; do not use a different interface to bypass MCP restrictions.

## Workspace

There is no MCP workspace identity or switch tool. For hosted OAuth, follow the browser consent flow and choose the intended **Workspace** when a picker appears. If it does not, confirm the active workspace in Cloud before authorizing. In [Cloud → Account center → Workspace](https://cloud.mobilerun.ai/devices?account=workspace), check **Active workspace**, then choose the intended one under **Switch workspace**. You can also reach this pane from the sidebar footer account button.

Switching in Cloud does not prove that the existing MCP token changed workspace. On a mismatch, ask the user to disconnect or sign out of the MCP connection in their host, clear that connection's cached authorization through the host's supported controls if it keeps reusing it, and reauthorize in the browser. After reconnecting, use `list_devices` to compare a known device ID from the selected workspace's [Devices](https://cloud.mobilerun.ai/devices) list. If there are no known devices or `list_devices` is not exposed, do not claim a match from inventory. Ask the user to confirm the workspace shown in fresh consent; if still uncertain, leave creation and purchases to the user in Cloud. Never ask the user to share a token.

## Phone creation

`create_device` has no billing selector. Do not call `create_device` to create a cloud phone. A request to create a phone is not consent to the workspace default.

In the intended workspace, send the user to [Devices](https://cloud.mobilerun.ai/devices) → **New device**. Have them choose the phone type, open **Billing**, and select **Per-minute** or **Subscription**. Have them review any charges and confirm creation for the intended type and quantity. If the chosen mode is unavailable, stop and explain why. Do not switch modes without the user's approval. Continue once the new device ID is available.

## Purchases and recovery

`connect_buy_proxy` provisions and bills a Connect proxy; it is not a quote or a dry run. For prices or unavailable purchasing tools, send the user to [Proxies](https://cloud.mobilerun.ai/proxies) → **Buy proxy** or to **Billing & plans** → [Add-ons](https://cloud.mobilerun.ai/billing?tab=add-ons) for device add-ons. Before any purchase, get explicit approval for the actual price and quantity the user reviewed. A generic yes is not enough; if the price or quantity changes, ask again.

For `numbers_create`, use `billingPreference: "included_only"` when no rental charge is authorized; it fails if included capacity is exhausted. `billingPreference: "included"` can fall back to paid rent. Some profiles enforce included-only capacity. If renting is unavailable through MCP, direct the user to [Phone numbers](https://cloud.mobilerun.ai/numbers) → **New** → **Rent phone number**, if offered.

| Situation | Next step for the user |
| --- | --- |
| 402 `MINUTE_BALANCE_EXHAUSTED` | In **Billing & plans** → [Usage](https://cloud.mobilerun.ai/billing?tab=usage), check **Phone credits**. Ask a billing admin to review the balance and limits or use [Add-ons](https://cloud.mobilerun.ai/billing?tab=add-ons) → **Top up** → **Phone credits**. Pause provisioning until resolved; don't top up or change billing modes for the user. |
| See billing or review the workspace plan | Open [Billing & plans](https://cloud.mobilerun.ai/billing) → **Plans** for plan details, **Usage** for balance and consumption, or **Invoices & payment method** for the billing portal. |
| 403 or action unavailable in MCP | Recheck the workspace and the user's access. Give the relevant dashboard path below. If the control is missing or disabled there too, ask a workspace or billing admin to review it; don't retry with broader credentials. |
| Stop or delete an eligible phone | In [Devices](https://cloud.mobilerun.ai/devices), choose **View as Table** if needed, find the row, and open its actions menu → **Stop device** or **Delete device** when offered. Deletion is irreversible. Subscription phones and Cloud iOS do not support stop. |
| Cancel a device subscription | In [Devices](https://cloud.mobilerun.ai/devices), find the row → **Manage device** → **Billing** → **Cancel subscription** → select the subscription → **Remove device** and review the confirmation. Ask a billing admin if unavailable. If it is included in the workspace plan rather than a separate subscription, review **Billing & plans** → **Plans**. Report a scheduled cancellation as scheduled, not as immediate removal. |
| Cancel a billed Connect proxy | In [Proxies](https://cloud.mobilerun.ai/proxies), open the proxy row's actions menu → **Cancel proxy** and review the confirmation. Disconnecting a phone from a proxy or deleting a saved configuration is not cancellation. |
