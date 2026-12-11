# Cloud resources and allocation

API key scope determines access. There is no client-side billing mode. Obtain approval before paid or destructive operations, and clean up resources created by this run, not resources supplied by ID.

`CloudPhoneNumber` from `mobilerun.core.phone_number` and `CloudMailbox` from `mobilerun.core.mailbox` create an owned resource when awaited or entered; passing an ID retrieves an existing one. The caller closes each handle. A created resource is released on close unless retained; a borrowed resource is not released. Number attachment uses `await number.attach(phone)` and `await number.detach()`; only a link made by this handle is detached on close. A mailbox does not require a phone.

Creation accepts `billing_preference`: `included` uses included allowance first; checkout provides a payment link when payment is needed. `included_only` never rents; `rent` always rents. Omit it for the server default. In Python, default `checkout="error"` raises `PaymentRequired` carrying the link without printing or opening it; use `on_checkout`, `checkout="print"` or `checkout="browser"` to handle checkout. The CLI prints the URL and opens a browser where available. CLI `--plan` accepts the same values; even `--plan included_only` needs `--yes` non-interactively. Included quota is a snapshot, not a reservation. SMS sends can cost money. Do not log OTPs.

Clients check IDs, unknown keys and basic types. API-owned limits, formats and enum values are validated by the server; display its 400/422 reason. Core normalizes country case. See [payments](payments.md) for checkout and [proxies](proxies.md) for Connect resources.
