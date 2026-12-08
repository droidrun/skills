# Webhooks

Endpoint management works under `no_commerce`, but it is not a dry run: registration creates a cloud resource, and ping sends a real outbound POST. Get approval before running either. If asked to display the signing secret, show it once in a private terminal, never in logs, CI output, or a saved transcript.

## CLI

| Command | Behavior |
| --- | --- |
| `mobilerun webhook register [URL]` | Prompts only for the URL if omitted. Defaults to `workflow.step.emit` (flow results; see the [event catalogue](https://docs.mobilerun.ai/webhooks)); repeat `--event-type EVENT` to override. Reuses a compatible endpoint for the same URL without changing it. Shows the signing secret only on creation, including with `--json`; never log that output. |
| `mobilerun webhook list` | Lists endpoints; `--json` returns metadata. |
| `mobilerun webhook get [ID]` | Inspects one endpoint; `--json` returns metadata. |
| `mobilerun webhook ping [ID]` | Sends a signed `webhook.test` POST and reports the HTTP result if available. Exits nonzero on failure. |
| `mobilerun webhook delete [ID]` | Deletes an endpoint. Confirms by default; `--yes` (or `-y`) skips confirmation and is required non-interactively. Only delete endpoints you own or are authorized to remove. |

`get`, `ping` and `delete` offer an interactive picker without an ID; scripts must pass one. List, get and the picker mask URL query values, not paths. Omitting the URL keeps it out of shell history, but the prompt echoes it.

## Python API

All `CloudWebhooks` methods are async. Register only when authorized to create an endpoint:

```python
from mobilerun.core.webhooks import CloudWebhooks
from mobilerun.models import WebhookEndpoint


async def register_endpoint(
    url: str, event_types: list[str], creation_key: str
) -> WebhookEndpoint:
    hooks = CloudWebhooks(billing="no_commerce")
    return await hooks.register(
        url, event_types=event_types, idempotency_key=creation_key
    )
```

Call with `await register_endpoint(...)` from async code, passing only the event types the receiver needs. Store `endpoint.secret.get_secret_value()` securely when a secret is returned; an idempotent replay does not reveal it again. An empty `event_types` list subscribes to all deliverable events; use it only as an intentional opt-in.

`register` accepts an optional idempotency key. Generate a new key per creation attempt and reuse it only to retry that attempt with the same request body. Use a new key to intentionally recreate an endpoint after deletion; replaying the old key returns HTTP 404.

- `await hooks.list()` returns all pages, including non-HTTP destinations; `await hooks.get(endpoint_id)` returns endpoint metadata.
- `await hooks.find_by_url(url)` can return an endpoint that is inactive, blocked, or subscribed to different events. Reuse it only when `endpoint.state == "ACTIVE"`, `endpoint.health != "blocked"`, and its subscriptions cover the request: if you requested all events (empty filter), `endpoint.event_types` must also be empty; otherwise it must be empty (all events) or contain every requested event type. Report an incompatible match without mutating it. A match does not grant ownership. Unlike CLI registration, Python `register` does not reuse a match automatically.
- `await hooks.ping(endpoint_id)` returns `(success, http_status)`; the status can be `None`. A successful ping proves test connectivity, not delivery of future events. `await hooks.delete(endpoint_id)` deletes by UUID.
- `validate_webhook_url(url)` is synchronous: it returns the normalized HTTPS URL without network I/O or raises `CloudValidationError` for invalid input.

## Delivery verification

Before parsing JSON, verify `x-mobilerun-signature` (`sha256=<hex>`). Use the endpoint's signing secret as the HMAC-SHA256 key and sign the exact `x-mobilerun-timestamp` header bytes, a literal `.` and the unmodified request body bytes (backend signing contract). Compare in constant time. Reject missing or malformed headers and timestamps more than about five minutes from the current time; the timestamp is Unix milliseconds. Do not reserialize JSON to verify it. Bearer auth is not supported.

Use `x-mobilerun-event-id` as the deduplication key before processing retries. Deliveries also include `x-mobilerun-event-type`, `x-mobilerun-delivery-id` and `x-mobilerun-source`.

## Common mistakes

- Treating the signing secret as a bearer token: use it only to verify the HMAC.
- Treating a successful ping as proof that later event deliveries reached the receiver. Check receiver logs or delivery history for actual deliveries.
