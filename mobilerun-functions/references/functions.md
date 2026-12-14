# Serverless Functions

Use a function for saved Python logic; use a sandbox for temporary commands and
shared files. Functions use function minutes. Obtain permission for that
usage before running; see [function usage](https://docs.mobilerun.ai/credits).
This skill was written for mobilerun-functions 0.2.0 or newer. Install the exact
package version published by the chosen hosted runtime, rather than assuming
the newest local package is compatible.

## Write, inspect, and run locally

Fetch the runtime catalog before choosing a hosted Python runtime. Read its
Python/package versions and defaults; do not assume the local
interpreter is available in the cloud.

```bash
(
set -euo pipefail
cd "<absolute scratch path>" || exit 1
. ./mobilerun-env.sh
curl --fail-with-body -sS "$BASE/compute/functions/runtimes" -H @<(auth_header) > runtimes.json || exit 1
jq '.data' runtimes.json
jq '[.data.items[] | select(.status == "supported")]' runtimes.json > supported-runtimes.json
# Set RUNTIME_CHOICE explicitly when several supported candidates need a decision.
RUNTIME_CHOICE=${RUNTIME_CHOICE:-$(jq -r '
  map(select(.default == true)) | if length == 1 then .[0].id else empty end
' supported-runtimes.json)}
if [ -z "$RUNTIME_CHOICE" ]; then
  RUNTIME_CHOICE=$(jq -r 'if length == 1 then .[0].id else empty end' supported-runtimes.json)
fi
[ -n "$RUNTIME_CHOICE" ] || { printf 'Choose a supported runtime from supported-runtimes.json with the user\n' >&2; exit 1; }
jq -e --arg id "$RUNTIME_CHOICE" '.[] | select(.id == $id)' supported-runtimes.json > runtime.json || exit 1
RUNTIME_VERSION=$(jq -er '.id | select(type == "string" and length > 0)' runtime.json) || exit 1
FUNCTIONS_SDK_VERSION=$(jq -er '.packages["mobilerun-functions"] | select(type == "string" and length > 0)' runtime.json) || exit 1
HOSTED_PYTHON=$(jq -r '.python // empty' runtime.json)
printf 'RUNTIME_VERSION=%q\nFUNCTIONS_SDK_VERSION=%q\nHOSTED_PYTHON=%q\n' \
  "$RUNTIME_VERSION" "$FUNCTIONS_SDK_VERSION" "$HOSTED_PYTHON" >> mobilerun-state.sh
)
```

Read the candidates first and confirm the chosen runtime is supported and
publishes package 0.2.0 or newer. If the supported default is unsuitable, set
`RUNTIME_CHOICE` to a suitable supported ID and rerun the block. When no supported
default exists, choose from supported runtimes; if several remain, ask the user.
Never persist an empty runtime or package version: fail the block instead.
Prefer an interpreter matching its published Python major/minor. Only when the catalog
omits Python, use the 0.2.0 wheel requirement `>=3.11,<3.14` as a fallback.
The following block checks installed interpreters before creating a private
environment, including an available version manager (`uv python find <version>`)
before asking to install Python. Use an existing matching interpreter; if none
fits, stop, state which Python is needed and ask before downloading one.
Each later local command activates it. The scaffold command is `new`, not `init`.

```bash
(
set -euo pipefail
cd "<absolute scratch path>" || exit 1
. ./mobilerun-env.sh
PYTHON_MINOR=$(printf '%s' "$HOSTED_PYTHON" | cut -d. -f1-2)
LOCAL_PYTHON=
CANDIDATES=("python$PYTHON_MINOR" python3 python3.13 python3.12 python3.11)
if command -v uv > /dev/null 2>&1; then
  # Find an already installed interpreter without downloading one.
  UV_PYTHON=$(UV_PYTHON_DOWNLOADS=never uv --offline python find "${PYTHON_MINOR:->=3.11,<3.14}" 2>/dev/null || true)
  if [ -n "$UV_PYTHON" ]; then CANDIDATES+=("$UV_PYTHON"); fi
fi
for candidate in "${CANDIDATES[@]}"; do
  command -v "$candidate" > /dev/null 2>&1 || continue
  if TARGET_PYTHON="$HOSTED_PYTHON" "$candidate" - <<'PYTHON'
import os, sys
requested = os.environ.get("TARGET_PYTHON")
version = sys.version_info[:2]
compatible = (version == tuple(map(int, requested.split(".")[:2]))
              if requested else (3, 11) <= version < (3, 14))
sys.exit(0 if compatible else 1)
PYTHON
  then LOCAL_PYTHON=$candidate; break; fi
done
[ -n "$LOCAL_PYTHON" ] || { printf 'No matching installed Python; ask before downloading the version in runtime.json\n' >&2; exit 1; }
"$LOCAL_PYTHON" -m venv .venv
. ./.venv/bin/activate
python -m pip install "mobilerun-functions==$FUNCTIONS_SDK_VERSION"
env -u MOBILERUN_API_KEY python -m mobilerun_functions new hello.py
)
```

Replace `hello.py` with this tiny device-free example. It needs no external
network access, so its example manifest has `hosts:[]`. For network functions,
declare the approved hosts instead. Before reuse, read the pinned version's
manifest and input/output schemas; confirm every requested host, including later
URL inputs and redirects, is covered. Explain that URL inputs can reach only
declared hosts and ask which hosts to allow. Keep secrets out of source, input
and results. Keep all code in one file and work inside the entry point: inspection imports the file and runs
top-level code.

```python
from pydantic import BaseModel
from mobilerun_functions import Context, script


class Input(BaseModel):
    name: str = "world"


class Output(BaseModel):
    message: str


@script
def main(input: Input, ctx: Context) -> Output:
    ctx.log.info("greeting created")
    return Output(message=f"Hello, {input.name}!")
```

Use exactly one bare `@script`, a Pydantic input model, and a supported typed
return. Inspection checks the contract; local execution checks code locally;
only a hosted run proves the cloud path.

```bash
(
set -euo pipefail
cd "<absolute scratch path>" || exit 1
. ./mobilerun-env.sh
. ./.venv/bin/activate
env -u MOBILERUN_API_KEY python -m mobilerun_functions inspect hello.py > inspection.json
printf '{"name":"Ada"}\n' > input.json
env -u MOBILERUN_API_KEY python -m mobilerun_functions run hello.py --input-file input.json --result-file result.json
jq '{ok,outcome,input,result}' result.json
jq -e '.ok == true and .outcome == "succeeded" and .result.message == "Hello, Ada!"' result.json
jq -n --rawfile source hello.py --arg runtime "$RUNTIME_VERSION" \
  '{source:$source,runtimeVersion:$runtime,manifest:{hosts:[],credentials:[],scopes:[]}}' > source-body.json
VALIDATION_KEY=${VALIDATION_KEY:-$(new_key)}
printf 'VALIDATION_KEY=%q\n' "$VALIDATION_KEY" >> mobilerun-state.sh
curl --fail-with-body -sS "$BASE/compute/functions/validations?waitS=25" -H @<(auth_header) \
  -H 'Content-Type: application/json' -H "Idempotency-Key: $VALIDATION_KEY" \
  --data-binary @source-body.json > source-validation.json || exit 1
VALIDATION_ID=$(jq -er '.data.id | select(type == "string" and length > 0)' source-validation.json) || exit 1
printf 'VALIDATION_ID=%q\n' "$VALIDATION_ID" >> mobilerun-state.sh
printf 'unset VALIDATION_KEY\n' >> mobilerun-state.sh
unset VALIDATION_KEY
DEADLINE=$((SECONDS + 120))
while :; do
  curl --fail-with-body -sS "$BASE/compute/functions/validations/$VALIDATION_ID?waitS=25" -H @<(auth_header) > source-validation.json || exit 1
  jq -e '.data.status != "pending"' source-validation.json > /dev/null && break
  [ "$SECONDS" -lt "$DEADLINE" ] || { printf 'Source validation pending\n' >&2; exit 1; }
  sleep 3
done
jq '.data' source-validation.json
jq -e '.data.valid == true' source-validation.json
)
```

If validation is pending, poll with a bounded deadline. Inspect errors and
warnings before uploading. Rejected validation is not permission to skip it.

## Package interface

`inspect` emits `requires` alongside input/output schemas. On failure it emits
`errors` with codes, source lines and repair hints; `error` is the first issue.
Use those diagnostics rather than guessing imports or bypassing inspection.

`run` takes `--input-file` and `--result-file`. The result file contains
`ok`, `outcome` and `result` on success, or `ok: false` and an `error` object.
When input validates, the envelope also includes `input` with applied defaults
when representable within the package's envelope rules. It may contain user
data: keep it private. Exit 0 can mean a partial outcome; inspect the envelope.
Invalid input and failed runs write an error envelope; contract/runner failures
may produce no result file. Do not read a stale result after a failed invocation.

The plain `Context` above is supported. For platform resources,
declare interfaces in a `Context` subclass instead of creating API clients or
reading keys in the function. `inspect` reports those requirements. Device
bindings use `mobilerun_core.AsyncDevice` with an async entry point; install the
package's device extra only when needed. Credentials use package-bound
`binding(package=...)`; do not pass secret values as business input.
Mailbox and Proxy bindings can use `MOBILERUN_API_KEY` against the cloud API
without `--cloud`; device target defaults to cloud. Tasks requires `--cloud`
and an existing device; AI also uses the cloud connection. These calls can cost
money. Removing `--cloud` alone does not isolate a local test. Use
`env -u MOBILERUN_API_KEY` for inspection and local runs as above unless the user
approved a cloud-bound local test. Do not construct clients or embed keys to
bypass a missing binding. Use the installed package help and
[function docs](https://docs.mobilerun.ai/agents/functions) for binding options.

Use `async def main` and `await ctx.files.upload(...)` to create a File, then
`await ctx.artifacts.add(...)` to attach a File to the run result. Local execution
uses local sinks, even with `--cloud`; a local artifact does not prove hosted storage or delivery. State and datasets are
opt-in; read the package documentation and runtime capabilities before using
them. A function result alone does not configure routine delivery.
