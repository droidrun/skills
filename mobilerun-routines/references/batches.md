# Batches and extra scheduled runs

A trigger schedule decides when a routine normally runs. An extra scheduled run
plans one future “Run now” without replacing that trigger. A batch supplies
many inputs to an existing routine; it is not a loop invented inside a function.
First finish the routine's Check → Test run → activation path.

## Discover the request contract

Fetch the public OpenAPI document and read the complete operations before
writing a request. The routine document schema describes the routine, not these
separate resources:

```bash
(
set -euo pipefail
cd "<absolute scratch path>" || exit 1
. ./mobilerun-env.sh
curl --fail-with-body -sS https://api.mobilerun.ai/v1/openapi.json > openapi.json || exit 1
jq '
  def refs: [.. | objects | .["$ref"]? // empty] | unique;
  . as $spec |
  (.paths | with_entries(select(
    (.key | startswith("/routines/{flowId}/scheduled-runs")) or
    (.key | startswith("/routines/{flowId}/batches"))))) as $paths |
  def closure($seen; $todo):
    if ($todo | length) == 0 then $seen else
      $todo[0] as $ref |
      if ($seen | index($ref)) != null then closure($seen; $todo[1:]) else
        ($spec | getpath($ref | ltrimstr("#/") | split("/"))) as $schema |
        closure($seen + [$ref]; $todo[1:] + ($schema | refs))
      end
    end;
  closure([]; ($paths | refs)) as $refs |
  {paths:$paths, components:{schemas:
    (reduce $refs[] as $ref ({};
      if ($ref | startswith("#/components/schemas/")) then
        .[$ref | split("/") | last] = ($spec | getpath($ref | ltrimstr("#/") | split("/")))
      else . end))}}
' openapi.json > batch-contract.json
jq . batch-contract.json
)
```

Resolve any schema references in the saved document. Read the API's current
input rules, limits, pagination, status fields and error responses; never infer
batch eligibility from whether the underlying function is device-free.

Save a nonempty key from `new_key` in `mobilerun-state.sh` before each create
POST. On retry, source and reuse it with the identical body. Save the returned
resource ID before unsetting the key in the state file, as in the golden path.

## Extra scheduled run

Use `POST /routines/{flowId}/scheduled-runs` with a saved idempotency key and the
approved `runAt` (RFC 3339 with an offset) and payload. Confirm local time and
IANA timezone with the user before deriving the timestamp. Read the current
request schema: scheduled-run payload rules differ from ordinary trigger runs.
Record the returned scheduled-run ID. List with
`GET /routines/{flowId}/scheduled-runs`, exhaust pagination, and use the schema's
history filter when looking for completed work. Confirm the resulting execution
through the execution API. Cancel unwanted pending work with
`POST /routines/{flowId}/scheduled-runs/{scheduledRunId}/cancel`; inspect its
response because cancellation may race dispatch.

## Batch

Use `POST /routines/{flowId}/batches` with a saved idempotency key and approved items
matching the discovered schema. Show item count, inputs, authorized existing
phone pool if required, parallelism, retries and side effects before starting.
A batch multiplies paid work; do not purchase or provision phones for a test.
On an empty pool or eligibility refusal, report the owner error rather than
adding a device or bypassing admission.

Record the batch ID. Monitor `GET /routines/{flowId}/batches/{batchId}` and paginate
its `/items`. Read `/results` as `application/x-ndjson` (JSON Lines): one object
per item in index order, without pagination. Inspect each item's execution and result;
an accepted batch or successful subset does not establish total success. Use a
bounded deadline for polling. Read `PATCH` semantics before suspend/resume and
`POST /routines/{flowId}/batches/{batchId}/cancel` before cancellation. Suspending
or cancelling a batch does not reverse side effects already completed. Do not
retry the entire batch just because some items failed; inspect per-item results
and the API's retry controls first. Clean up pending scheduled work and cancel
disposable batches before deleting the test routine.
