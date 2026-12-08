# Cloud number inventory and capacity

List existing numbers first. Use `billingPreference: "included_only"` unless the user explicitly approves a paid rental and this connection supports it. Follow `account-and-billing`. Read SMS only when the user's request requires reading messages and they approve the read. Do not read SMS for signup verification; follow **Signup and verification** in `mobilerun`.

**Tools where exposed:** `numbers_capacity`, `numbers_countries`, `numbers_create`, `numbers_get`, `numbers_list`, `numbers_messages`, `numbers_update`, `numbers_send`, `numbers_delete`. Get explicit approval before sending messages or scheduling cancellation.

[Cloud Numbers](https://cloud.mobilerun.ai/numbers) · [Mobilerun docs](https://docs.mobilerun.ai/identity/numbers.md)
