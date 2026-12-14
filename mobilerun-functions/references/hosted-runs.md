# Hosted versions, runs and logs

Continue after [authoring and source validation](functions.md).

## Upload and wait for a ready version

The device-free example requests no API permissions (`apiKey.permissions: {}`).
Omitting `apiKey` selects full access, not a no-key mode. **Known API limitation:**
the API currently rejects an empty permission map with HTTP 422
`compute_api_key_invalid`. Stop, show the error and explain that this example
cannot proceed with its empty grant. Let the user choose a concrete grant;
do not prescribe an unused permission as minimal. Never retry by omitting `apiKey`
or widening permissions. Keep this example blocked on that response; do not
silently substitute another permission set.
Fetch the public contract from `$BASE/openapi.json`; read `ComputeIssuedApiKey`,
the upload request schemas and operation descriptions. A 404 at a guessed URL
outside `$BASE` does not mean no contract exists. Never invent grants or widen
access without approval.
For code that needs platform APIs, derive the minimum required permissions from
its declared requirements and the public API contract, then obtain approval;
never default to a full-access key. The catalog-selected `runtimeVersion` from
source validation also pins uploads and new versions.

```bash
(
set -euo pipefail
cd "<absolute scratch path>" || exit 1
. ./mobilerun-env.sh
UPLOAD_KEY=${UPLOAD_KEY:-$(new_key)}
printf 'UPLOAD_KEY=%q\n' "$UPLOAD_KEY" >> mobilerun-state.sh
jq --arg suffix "${UPLOAD_KEY:0:8}" \
  '. + {name:("Greeting example " + $suffix),apiKey:{permissions:{}}}' source-body.json > upload.json
curl --fail-with-body -sS "$BASE/compute/functions" -H @<(auth_header) \
  -H 'Content-Type: application/json' -H "Idempotency-Key: $UPLOAD_KEY" \
  --data-binary @upload.json > function.json || exit 1
FUNCTION_ID=$(jq -er '.data.id | select(type == "string" and length > 0)' function.json) || exit 1
printf 'FUNCTION_ID=%q\n' "$FUNCTION_ID" >> mobilerun-state.sh
printf 'unset UPLOAD_KEY\n' >> mobilerun-state.sh
unset UPLOAD_KEY
VERSION=$(jq -er '.data.latestVersion.version | select(type == "number" and . > 0)' function.json) || exit 1
printf 'VERSION=%q\n' "$VERSION" >> mobilerun-state.sh
)
```

Poll the version until `ready` or `rejected`, with a bounded deadline:

```bash
(
set -euo pipefail
cd "<absolute scratch path>" || exit 1
. ./mobilerun-env.sh
DEADLINE=$((SECONDS + 120))
while :; do
  curl --fail-with-body -sS "$BASE/compute/functions/$FUNCTION_ID/versions/$VERSION" -H @<(auth_header) > version.json || exit 1
  jq -e '.data.status == "ready" or .data.status == "rejected"' version.json > /dev/null && break
  [ "$SECONDS" -lt "$DEADLINE" ] || { printf 'Version inspection pending\n' >&2; exit 1; }
  sleep 3
done
jq '.data | {version,status,inspectError}' version.json
jq -e '.data.status == "ready"' version.json
)
```

On rejection, inspect `inspectError` and fix `hello.py`. Rerun the authoring
validation block: it rebuilds `source-body.json` from the edited file, inspects
and locally runs it, then requires successful remote validation. Only then POST
a new immutable version below. Do not reuse stale source JSON. This updates an
existing function without changing its stable ID:

```bash
(
set -euo pipefail
cd "<absolute scratch path>" || exit 1
. ./mobilerun-env.sh
jq '. + {apiKey:{permissions:{}}}' source-body.json > version-body.json
VERSION_KEY=${VERSION_KEY:-$(new_key)}
printf 'VERSION_KEY=%q\n' "$VERSION_KEY" >> mobilerun-state.sh
curl --fail-with-body -sS "$BASE/compute/functions/$FUNCTION_ID/versions" -H @<(auth_header) \
  -H 'Content-Type: application/json' -H "Idempotency-Key: $VERSION_KEY" \
  --data-binary @version-body.json > new-version.json || exit 1
jq '.data' new-version.json
VERSION=$(jq -er '.data.version | select(type == "number" and . > 0)' new-version.json) || exit 1
printf 'VERSION=%q\n' "$VERSION" >> mobilerun-state.sh
printf 'unset VERSION_KEY\n' >> mobilerun-state.sh
unset VERSION_KEY
)
```

Read its returned version number and wait for readiness as above. Do not assume
that an accepted upload is runnable or that latest equals latest ready.

## Direct hosted run and logs

Use the ready `VERSION`. Before **any** hosted run (including routine verification),
read that pinned version's `apiKey` selection and report it truthfully. Full access
requires explicit approval; an omitted upload field did not mean no API key.
Stop if the selection is missing or differs from the approved permissions.
Direct runs need no device unless the code needs one.

```bash
(
set -euo pipefail
cd "<absolute scratch path>" || exit 1
. ./mobilerun-env.sh
curl --fail-with-body -sS "$BASE/compute/functions/$FUNCTION_ID/versions/$VERSION" -H @<(auth_header) > version-before-run.json || exit 1
jq -e '.data.status == "ready"' version-before-run.json
jq -e '.data.apiKey | select(type == "object" and (has("permissions") or .full == true))' version-before-run.json
)
```

Report that selection to the user and confirm it matches their approval before
running the next block. If it does not, stop and resolve the permission choice.

```bash
(
set -euo pipefail
cd "<absolute scratch path>" || exit 1
. ./mobilerun-env.sh
jq -n --argjson version "$VERSION" --slurpfile input input.json \
  '{version:$version,input:$input[0],timeoutS:60,waitS:30}' > function-run-body.json
RUN_KEY=${RUN_KEY:-$(new_key)}
printf 'RUN_KEY=%q\n' "$RUN_KEY" >> mobilerun-state.sh
curl --fail-with-body -sS "$BASE/compute/functions/$FUNCTION_ID/runs" -H @<(auth_header) \
  -H 'Content-Type: application/json' -H "Idempotency-Key: $RUN_KEY" \
  --data-binary @function-run-body.json > function-run.json || exit 1
RUN_ID=$(jq -er '.data.id | select(type == "string" and length > 0)' function-run.json) || exit 1
printf 'RUN_ID=%q\n' "$RUN_ID" >> mobilerun-state.sh
printf 'unset RUN_KEY\n' >> mobilerun-state.sh
unset RUN_KEY
RUN_DEADLINE=$((SECONDS + 180))
while :; do
  curl --fail-with-body -sS "$BASE/compute/runs/$RUN_ID?waitS=30" -H @<(auth_header) > function-result.json || exit 1
  jq -e '.data.endedAt != null' function-result.json > /dev/null && break
  [ "$SECONDS" -lt "$RUN_DEADLINE" ] || { printf 'Run still pending\n' >&2; exit 1; }
  sleep 2
done
jq '.data | {status,outcome,result,errorCode,stdout,stderr,truncated,logs}' function-result.json
# Expected value for the greeting example; adapt to the user's success condition.
jq -e '.data.outcome == "succeeded" and .data.result.message == "Hello, Ada!"' function-result.json
)
```

HTTP 200/202 alone is not success. Poll until terminal and require a successful
outcome plus the expected result. Partial results need explicit user acceptance.
List summaries omit results; fetch the individual run for full output.
The log block checks the current log state first; only `pending` or `available`
starts bounded polling for a short-lived download link:

```bash
(
set -euo pipefail
cd "<absolute scratch path>" || exit 1
. ./mobilerun-env.sh
curl --fail-with-body -sS "$BASE/compute/runs/$RUN_ID" -H @<(auth_header) > log-run.json || exit 1
if ! jq -e '.data.logs == "pending" or .data.logs == "available"' log-run.json > /dev/null; then
  printf 'No logs available for this run\n'
  exit 0
fi
LOG_DEADLINE=$((SECONDS + 60))
while :; do
  LOG_STATUS=$(curl -sS "$BASE/compute/runs/$RUN_ID/logs" -H @<(auth_header) \
    -o log-link.json -w '%{http_code}')
  [ "$LOG_STATUS" = 200 ] && break
  if [ "$LOG_STATUS" != 404 ] || ! jq -e '.. | strings | select(. == "logs_not_available")' log-link.json > /dev/null; then
    jq . log-link.json
    exit 1
  fi
  [ "$SECONDS" -lt "$LOG_DEADLINE" ] || { printf 'Logs still unavailable\n' >&2; exit 1; }
  sleep 1
done
LOG_URL=$(jq -er '.data.url' log-link.json)
curl --fail-with-body -sS "$LOG_URL" -o function.log || exit 1
)
```

Do not forward API authorization to the log URL. A short window after completion
can return 404 `logs_not_available` for a few seconds after the run ends;
re-read the run's log state and poll within
a bounded deadline. Persistent unavailability or an expired retention period
needs reporting; do not relaunch side effects just to get logs. Keep log links
private and request a new one after expiry.

SDK equivalents (verified in `@mobilerun/sdk` and `mobilerun-sdk` 6.6.0;
`mobilerun` below is an authenticated `MobilerunSDK` object, with the returned
`RUN_ID`): wait for logs before requesting the link. See the
[function-run helpers](https://docs.mobilerun.ai/sdk/helpers#function-runs) for
wait options and errors; do not re-run work merely to obtain logs.

```typescript
const run = mobilerun.compute.runs.fromId(RUN_ID); await run.waitLogs(); const logs = await run.logs();
```

```python
run = mobilerun.compute.runs.from_id(RUN_ID); run.wait_logs(); logs = run.logs()
```

The direct-run examples above apply only to directly started function runs.
For routine steps, inspect the execution's step body for stdout, stderr and
errors; its function run ID cannot be read through these direct-run routes.
For routine step failures, use `mobilerun-routines`.

## Cleanup

After deleting disposable routines that use the test function:

```bash
(
set -euo pipefail
cd "<absolute scratch path>" || exit 1
. ./mobilerun-env.sh
curl --fail-with-body -sS -X DELETE "$BASE/compute/functions/$FUNCTION_ID" -H @<(auth_header) || exit 1
)
```

Keep functions needed by the user's retained routine. Deletion removes the
function, not necessarily execution history or system log files: the service
may retain those until expiry. Report non-deletable records and their expiry
when available instead of claiming nothing remains.
More depth: https://docs.mobilerun.ai/agents/functions.
