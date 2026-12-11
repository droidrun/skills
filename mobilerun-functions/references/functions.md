# Serverless Functions

Use a function for saved Python logic; use a sandbox for temporary commands and
shared files. Functions consume function minutes. Obtain permission for that
usage before running; see [function usage](https://docs.mobilerun.ai/credits).
The local package requires Python >=3.11,<3.14. Choose a local interpreter
compatible with that package; hosted runtime availability comes from the API,
not that package requirement.

## Write, inspect, and run locally

Fetch the runtime catalog before choosing a hosted Python runtime. Read its
Python/package versions and defaults; do not assume the local
interpreter is available in the cloud.

```bash
(
set -euo pipefail
. ./mobilerun-env.sh
curl --fail-with-body -sS "$BASE/compute/functions/runtimes" -H @<(auth_header) > runtimes.json
jq '.data' runtimes.json
RUNTIME_VERSION=$(jq -er '.data.items[] | select(.default == true) | .id' runtimes.json)
printf 'RUNTIME_VERSION=%q\n' "$RUNTIME_VERSION" >> mobilerun-state.sh
)
```

Use a compatible `python3` to create a private environment. Each later local
command explicitly activates it. The scaffold command is `new`, not `init`.

```bash
(
set -euo pipefail
. ./mobilerun-env.sh
python3 -m venv .venv
. ./.venv/bin/activate
python -m pip install mobilerun-functions==0.2.0
python -m mobilerun_functions new hello.py
)
```

Replace `hello.py` with this tiny device-free example. It needs no external
network access. Keep secrets out of source, input and results. Keep all code in
one file and work inside the entry point: inspection imports the file and runs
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
. ./mobilerun-env.sh
. ./.venv/bin/activate
python -m mobilerun_functions inspect hello.py > inspection.json
printf '{"name":"Ada"}\n' > input.json
python -m mobilerun_functions run hello.py --input-file input.json --result-file result.json
jq '{ok,outcome,input,result}' result.json
jq -e '.ok == true and .outcome == "succeeded" and .result.message == "Hello, Ada!"' result.json
jq -n --rawfile source hello.py --arg runtime "$RUNTIME_VERSION" \
  '{source:$source,runtimeVersion:$runtime,manifest:{hosts:[],credentials:[],scopes:[]}}' > source-body.json
curl --fail-with-body -sS "$BASE/compute/functions/validations?waitS=25" -H @<(auth_header) \
  -H 'Content-Type: application/json' -H "Idempotency-Key: $(uuidgen)" \
  --data-binary @source-body.json > source-validation.json
VALIDATION_ID=$(jq -er '.data.id' source-validation.json)
DEADLINE=$((SECONDS + 120))
until curl --fail-with-body -sS "$BASE/compute/functions/validations/$VALIDATION_ID?waitS=25" -H @<(auth_header) > source-validation.json \
  && jq -e '.data.status != "pending"' source-validation.json > /dev/null; do
  [ "$SECONDS" -lt "$DEADLINE" ] || { printf 'Source validation pending\n' >&2; exit 1; }
  sleep 3
done
jq '.data' source-validation.json
jq -e '.data.valid == true' source-validation.json
)
```

If validation is pending, poll with a bounded deadline. Inspect errors and
warnings before uploading. Rejected validation is not permission to skip it.

## Package 0.2.0 details

`inspect` emits `requires` alongside input/output schemas. On failure it emits
`errors` with codes, source lines and repair hints; `error` is the first issue.
Use those diagnostics rather than guessing imports or bypassing inspection.

`run` still takes `--input-file` and `--result-file`. The result file contains
`ok`, `outcome` and `result` on success, or `ok: false` and an `error` object.
When input validates, the envelope also includes `input` with applied defaults
when representable within the package's envelope rules. It may contain user
data: keep it private. Exit 0 can mean a partial outcome; inspect the envelope.
Invalid input and failed runs write an error envelope; contract/runner failures
may produce no result file. Do not read a stale result after a failed invocation.

The plain `Context` above remains supported. For platform resources in 0.2.0,
declare interfaces in a `Context` subclass instead of creating API clients or
reading keys in the function. `inspect` reports those requirements. Device
bindings use `mobilerun_core.AsyncDevice` with an async entry point; install the
package's device extra only when needed. Credentials use package-bound
`binding(package=...)`; do not pass secret values as business input. Local
`--cloud` resolves declared bindings using the agent's securely supplied key;
leave it off for the device-free example. Use the installed package help and
[function docs](https://docs.mobilerun.ai/agents/functions) for binding options.

`ctx.files.upload` creates a File and `ctx.artifacts.add` attaches a File to the
run result. Local execution uses local sinks, even with `--cloud`; a local
artifact does not prove hosted storage or delivery. State and datasets are
opt-in; read the package documentation and runtime capabilities before using
them. A function result alone does not configure routine delivery.
