# When a routine runs

Fetch the live document schema for trigger shapes. Manual work uses the custom
trigger kind. Scheduled work can run once, on cron, or using RRULE. Ask for an
IANA timezone, explain daylight-saving behavior, and confirm the next intended
local occurrence. A jitter window randomizes timing; add one only when wanted.
Do not copy raw trigger API fields into the document: their shapes differ.

For “every weekday at 08:00 Berlin time”, the schedule intent is five-field
cron `0 8 * * 1-5`, timezone `Europe/Berlin`. Discover its document representation
in the current schema. For once, use an unambiguous timestamp. For RRULE, check
the supported frequency and starting-time semantics before promising a time.
Use the dry-run report and the saved trigger to check configuration.

Scheduled inputs are stored on the trigger. Define their schema and values
using the live document contract. For schedule Check, verification and Run now,
request payload fields overlay stored inputs for that run only; other stored
fields remain. Send `{}` to test the stored inputs unchanged. Custom inputs are validated
against the configured custom input schema. Both custom payload and stored
schedule values use the payload alias returned in `template-context`'s
`payloadAliases`, for example `{{event.payload.<field>}}`. Confirm with Check:
an unresolved template is a validation error. Bind earlier outputs using the
fetched output schemas and template context.
Check can reject payload-schema details that document validation accepted (e.g.
a JSON Schema `format`). Report it, show any constraint you remove, then rerun
Check and Test run; never skip verification.

## An endpoint for a backend

A custom trigger exposes an **authenticated API call**, not a public webhook.
Create the routine with the document API, verify it, and enable it first. Save
`TRIGGER_ID` from the routine response. Keep the API key on the calling server;
never place it in a public page or callback URL.

```bash
(
set -euo pipefail
cd "<absolute scratch path>" || exit 1
. ./mobilerun-env.sh
FIRE_KEY=${FIRE_KEY:-$(new_key)}
printf 'FIRE_KEY=%q\n' "$FIRE_KEY" >> mobilerun-state.sh
jq -n --slurpfile payload payload.json '{payload:$payload[0]}' > fire-body.json
curl --fail-with-body -sS "$BASE/triggers/$TRIGGER_ID/fire" -H @<(auth_header) \
  -H 'Content-Type: application/json' -H "Idempotency-Key: $FIRE_KEY" \
  --data-binary @fire-body.json > fired.json || exit 1
jq '{invocationId,enqueuedCount,deduplicated,blockedFlowCount}' fired.json
INVOCATION_ID=$(jq -er '.invocationId | select(type == "string" and length > 0)' fired.json) || exit 1
printf 'INVOCATION_ID=%q\n' "$INVOCATION_ID" >> mobilerun-state.sh
printf 'unset FIRE_KEY\n' >> mobilerun-state.sh
unset FIRE_KEY
curl --fail-with-body -sS "$BASE/routines/$FLOW_ID" -H @<(auth_header) > fire-health.json || exit 1
jq '.data | {enabled,status,blockedAt}' fire-health.json
if ! jq -e '.enqueuedCount > 0 or .deduplicated == true' fired.json > /dev/null; then
  printf 'No admitted executions; inspect blockedFlowCount and routine health\n'
  exit 0
fi
DEADLINE=$((SECONDS + 60))
while :; do
  curl --fail-with-body -sS "$BASE/routines/runs?invocationId=$INVOCATION_ID" -H @<(auth_header) > invocation-executions.json || exit 1
  jq -e '.items | length > 0' invocation-executions.json > /dev/null && break
  [ "$SECONDS" -lt "$DEADLINE" ] || { printf 'No execution visible yet\n' >&2; exit 1; }
  sleep 3
done
jq '.items | map({id,status})' invocation-executions.json
EXECUTION_ID=$(jq -er '.items[0].id | select(type == "string" and length > 0)' invocation-executions.json) || exit 1
printf 'EXECUTION_ID=%q\n' "$EXECUTION_ID" >> mobilerun-state.sh
)
```

Fire returns HTTP 202 with no `data` envelope. Use the invocation ID to find the
actual executions; keep polling until each admitted execution is terminal.
`deduplicated: true` means the earlier request with this key was accepted;
look up its invocation instead, even when `enqueuedCount` is zero. Otherwise
`enqueuedCount: 0` is not success: inspect enabled state, health, bindings,
cooldown, and eligibility. The optional `blockedFlowCount` counts distinct
routines excluded at admission; they produce no skipped execution. Check their
health, and poll only admitted executions using [runs and repair](runs-and-repair.md).
A positive count proves admission, not success. One trigger may fan out to
several routines/devices.
Reuse the same idempotency key and body for a retry; use a new key for new work.
Scheduled triggers cannot be fired through this route.

## Event triggers

App, device, and platform event triggers are **Soon**, even if discoverable
contracts expose them. Offer scheduling or custom fire as the available path.

More depth: https://docs.mobilerun.ai/routines/triggers.
