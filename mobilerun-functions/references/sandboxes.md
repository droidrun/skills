# Sandboxes

Use a sandbox when the user needs commands with shared files or a one-off Python
snippet. Use a Serverless Function for saved, typed, repeatable code. Sandboxes
use function minutes: obtain permission for usage, set a short lifetime, and
stop promptly. See [usage](https://docs.mobilerun.ai/credits); no phone is
needed for ordinary Python.

Create once and inspect readiness before execution. This example runs without
network access. Replace the command with the user's approved snippet, retaining
JSON escaping through `jq` when it contains quotes or newlines.

```bash
(
set -euo pipefail
cd "<absolute scratch path>" || exit 1
. ./mobilerun-env.sh
SANDBOX_KEY=${SANDBOX_KEY:-$(new_key)}
printf 'SANDBOX_KEY=%q\n' "$SANDBOX_KEY" >> mobilerun-state.sh
curl --fail-with-body -sS "$BASE/compute/sandboxes" -H @<(auth_header) \
  -H 'Content-Type: application/json' -H "Idempotency-Key: $SANDBOX_KEY" \
  -d '{"name":"One-off Python","timeoutS":300,"idleTimeoutS":60,"apiKey":{"permissions":{}}}' > sandbox.json || exit 1
SANDBOX_ID=$(jq -er '.data.id | select(type == "string" and length > 0)' sandbox.json) || exit 1
printf 'SANDBOX_ID=%q\n' "$SANDBOX_ID" >> mobilerun-state.sh
printf 'unset SANDBOX_KEY\n' >> mobilerun-state.sh
unset SANDBOX_KEY
READY_DEADLINE=$((SECONDS + 120))
while :; do
  curl --fail-with-body -sS "$BASE/compute/sandboxes/$SANDBOX_ID" -H @<(auth_header) > sandbox-state.json || exit 1
  STATUS=$(jq -r '.data.status' sandbox-state.json)
  [ "$STATUS" = running ] && break
  [ "$STATUS" != stopped ] || { printf 'Sandbox stopped before readiness\n' >&2; exit 1; }
  [ "$SECONDS" -lt "$READY_DEADLINE" ] || { printf 'Sandbox not running\n' >&2; exit 1; }
  sleep 2
done
jq '.data | {id,status}' sandbox-state.json
)
```

If `starting`, poll until `running` or a terminal failure with a bounded deadline.
Never exec before `running`. Then:

```bash
(
set -euo pipefail
cd "<absolute scratch path>" || exit 1
. ./mobilerun-env.sh
COMMAND_KEY=${COMMAND_KEY:-$(new_key)}
printf 'COMMAND_KEY=%q\n' "$COMMAND_KEY" >> mobilerun-state.sh
curl --fail-with-body -sS "$BASE/compute/sandboxes/$SANDBOX_ID/exec" -H @<(auth_header) \
  -H 'Content-Type: application/json' -H "Idempotency-Key: $COMMAND_KEY" \
  -d '{"command":"python -c '\''print(6 * 7)'\''","timeoutS":30,"waitS":30}' > command.json || exit 1
jq '.data' command.json
COMMAND_ID=$(jq -er '.data.commandId | select(type == "string" and length > 0)' command.json) || exit 1
printf 'COMMAND_ID=%q\n' "$COMMAND_ID" >> mobilerun-state.sh
printf 'unset COMMAND_KEY\n' >> mobilerun-state.sh
unset COMMAND_KEY
COMMAND_DEADLINE=$((SECONDS + 90))
while :; do
  curl --fail-with-body -sS "$BASE/compute/sandboxes/$SANDBOX_ID/commands/$COMMAND_ID?waitS=30" -H @<(auth_header) > command-result.json || exit 1
  jq -e '.data.status == "exited"' command-result.json > /dev/null && break
  [ "$SECONDS" -lt "$COMMAND_DEADLINE" ] || { printf 'Command still pending\n' >&2; exit 1; }
  sleep 2
done
jq '.data | {status,exitCode,timedOut,stdout,stderr,truncated}' command-result.json
jq -e '.data.exitCode == 0 and .data.timedOut == false and (.data.stdout | contains("42"))' command-result.json
)
```

HTTP 202 means the command is still running; poll its command ID to completion.
Require `exitCode: 0`, no timeout, and the intended stdout. Check `truncated`;
download output files before stopping when inline output is incomplete. For
networking, declare only the required exact hosts in `allowedHosts`; HTTPS and
host restrictions apply. Do not put secrets in command arguments or logs.

Always stop after completion, including failure paths:

```bash
(
set -euo pipefail
cd "<absolute scratch path>" || exit 1
. ./mobilerun-env.sh
curl --fail-with-body -sS -X DELETE "$BASE/compute/sandboxes/$SANDBOX_ID" -H @<(auth_header) || exit 1
STOP_DEADLINE=$((SECONDS + 60))
while :; do
  curl --fail-with-body -sS "$BASE/compute/sandboxes/$SANDBOX_ID" -H @<(auth_header) > sandbox-stopped.json || exit 1
  [ "$(jq -r '.data.status' sandbox-stopped.json)" = stopped ] && break
  [ "$SECONDS" -lt "$STOP_DEADLINE" ] || { printf 'Sandbox has not stopped\n' >&2; exit 1; }
  sleep 1
done
jq '.data | {id,status}' sandbox-stopped.json
)
```

Stopping can be asynchronous. Confirm it is stopped rather than assuming HTTP
202 means cleanup has finished. A stopped history record can remain visible.
More depth: https://docs.mobilerun.ai/sandboxes.
