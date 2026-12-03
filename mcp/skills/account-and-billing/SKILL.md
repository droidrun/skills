---
name: account-and-billing
description: Use when a Mobilerun MCP request involves a workspace, cloud phone creation, per-minute or subscription billing, a proxy or number purchase, or a billing or permission error.
---

# Account and billing

1. **Verify the workspace before creating or buying anything.** Ask which workspace the user intends. Compare `list_devices` against a known device ID from that workspace in Cloud. The list is a clue, not a workspace identity check; an empty list proves no workspace match. If the match is uncertain or wrong, stop and follow [workspace recovery](references/cloud-dashboard.md#workspace).
2. **For every new cloud phone**, follow the [Cloud device creation flow](references/cloud-dashboard.md#phone-creation).
3. **Get explicit approval before a purchase.** Confirm the item, quantity, and actual price the user reviewed, and state that it can charge immediately. If the tool does not quote the price, send the user to Cloud to review it before approving. Ask again if the price or quantity changes. A request to set up a fleet is not purchase approval. Approval does not override profile restrictions.

On 402, 403, unsupported actions, or missing tools, use the [Cloud dashboard paths](references/cloud-dashboard.md) instead of retrying blindly or switching to a broader profile.
