# Cloud number inventory and capacity

List existing numbers first with `numbers_list` if available. Otherwise, direct the user to [Cloud Numbers](https://cloud.mobilerun.ai/numbers) to check inventory before considering creation. If none fits and the user approves creating a number under the existing account entitlement, pass `billingPreference: "included_only"` to `numbers_create` if available. If the tool or option is unavailable or capacity is exhausted, explain the limit and stop; never use a different billing option. Read SMS only when the user's request requires reading messages and they approve the read. Do not read SMS for signup verification; follow **Signup and verification** in `mobilerun`.

**Tools where exposed:** `numbers_capacity`, `numbers_countries`, `numbers_create`, `numbers_get`, `numbers_list`, `numbers_messages`, `numbers_update`, `numbers_send`, `numbers_delete`. Get explicit approval before sending messages or scheduling cancellation.

[Cloud Numbers](https://cloud.mobilerun.ai/numbers) · [Mobilerun docs](https://docs.mobilerun.ai/identity/numbers.md)
