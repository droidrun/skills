---
name: grounded-extraction
description: Use when a Mobilerun task extracts structured facts from app screens, inspects a photo gallery, or needs verification screenshots that exceed the inline limit.
---

# Grounded extraction

Every reported fact needs a source on the same screen or listing. A valid output schema does not prove that the values are true.

## Write the `run_task` goal and schema

Put the extraction procedure in `task`, and send `outputSchema` as a JSON Schema object with `run_task` at dispatch when exposed. Require a `value` and a `source` for each field. `source` is a verbatim on-screen quote, not the agent's explanation. Use `null` for an unverified value and for any unavailable quote. For example, a schema for two listing fields:

```json
{
  "type": "object",
  "properties": {
    "condition": {
      "type": "object",
      "properties": {
        "value": {"type": ["string", "null"]},
        "source": {"type": ["string", "null"]}
      },
      "required": ["value", "source"]
    },
    "activeSince": {
      "type": "object",
      "properties": {
        "value": {"type": ["string", "null"]},
        "source": {"type": ["string", "null"]}
      },
      "required": ["value", "source"]
    }
  },
  "required": ["condition", "activeSince"]
}
```

Include these instructions in the goal as applicable:

- Open **Read more** or its equivalent before quoting a description. Scroll through the expanded text. If a tool still clips it, verify the passage on screen instead of treating a clipped preview as complete.
- Read **Active since** next to its label on the correct profile. Do not substitute the listing's posting date. If the description says a part must be replaced, do not report the item as fully working; quote the caveat. If sources conflict or remain unreadable after rechecking, preserve any relevant quote and leave the disputed value unverified.
- Open a full-screen gallery and read the total from the counter or thumbnail strip first. Start at the first photo and advance one photo at a time. Verify the position after each swipe, and stop after the last distinct position. If the count is not exposed, report the number inspected and whether coverage is uncertain; do not infer a total from repeated images.
- Request a verification screenshot for each field group only if **Payment handoff** in the `mobile-tasks` task guidance permits capture while its source is visible. If a fare appears alongside possible card details, skip screenshots and evidence. Ask the agent to identify the screen or step for each group. Do not assume requesting evidence guarantees a screenshot was captured.

## Verify before reporting

Before fetching summaries or evidence, apply **Payment handoff** in the `mobile-tasks` task guidance. A pre-checkout fare alone is not payment data; if payment approval may be pending or card details may be visible alongside it, skip summaries and evidence. If the handoff says to skip evidence, stop here; do not capture or request a screenshot, including through Cloud.

Review task output from `get_task_summary` and captured evidence from `get_task_media_screenshot` where exposed. Otherwise, link [Cloud Activity](https://cloud.mobilerun.ai/activity) for available task screenshots. Match evidence to the listing and source labels before reporting a value. Mark fields unverified when evidence is missing or inconclusive. A later live capture cannot verify a screen the task already left. Do not copy raw media URLs or unreviewed screenshots into reports.

## Oversize live screenshots

Use the following options only if the [payment check above](#verify-before-reporting) permits evidence. If `get_device_screenshot({deviceId})` is available, use it only under the `mobile-tasks` manual-action rules. It returns an inline PNG and fails above 256 KiB. If the evidence screen is still visible but the tool is unavailable or the capture is too large, direct the user to Cloud **Devices** → **View stream** → **Take screenshot**. Find saved captures under **Devices** → **Manage device** → **Media** → **Screenshots**.

Load the `mobile-tasks` skill by name for task execution and when to use direct device controls.
