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
. ./mobilerun-env.sh
curl --fail-with-body -sS https://api.mobilerun.ai/v1/openapi.json > openapi.json
jq '.paths["/routines/{flowId}/scheduled-runs"],
    .paths["/routines/{flowId}/batches"],
    .paths["/routines/{flowId}/batches/{batchId}"]' openapi.json
)
```

Resolve any schema references in the saved document. Read the API's current
input rules, limits, pagination, status fields and error responses; never infer
batch eligibility from whether the underlying function is device-free.

## Extra scheduled run

Use `POST /routines/{flowId}/scheduled-runs` with an idempotency key and the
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

Use `POST /routines/{flowId}/batches` with an idempotency key and approved items
matching the discovered schema. Show item count, inputs, authorized existing
phone pool if required, parallelism, retries and side effects before starting.
A batch multiplies paid work; do not purchase or provision phones for a test.
On an empty pool or eligibility refusal, report the owner error rather than
adding a device or bypassing admission.

Record the batch ID. Monitor `GET /routines/{flowId}/batches/{batchId}` and page
through its `/items` and `/results`. Inspect each item's execution and result;
an accepted batch or successful subset does not establish total success. Use a
bounded deadline for polling. Read `PATCH` semantics before suspend/resume and
`POST /routines/{flowId}/batches/{batchId}/cancel` before cancellation. Suspending
or cancelling a batch does not reverse side effects already completed. Do not
retry the entire batch just because some items failed; inspect per-item results
and the API's retry controls first. Clean up pending scheduled work and cancel
disposable batches before deleting the test routine.
