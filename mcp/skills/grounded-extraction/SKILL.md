---
name: grounded-extraction
description: Use when a Mobilerun task extracts structured facts from app screens, inspects a photo gallery, or needs verification screenshots that exceed the inline limit.
---

# Grounded extraction

Every reported fact needs a source on the same screen or listing. A valid output schema does not prove that the values are true.

## Write the `run_task` goal and schema

Put the extraction procedure in `task`, and send `outputSchema` as a JSON Schema object when exposed. Require a `value` and a `source` for each field. `source` is a verbatim on-screen quote, not the agent's explanation. Use `null` for an unverified value and for any unavailable quote. For example, a schema for two listing fields:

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
- Request a verification screenshot for each field group while its source is visible, such as the expanded description and the profile header. Ask the agent to identify the screen or step for each group. Do not assume requesting evidence guarantees a screenshot was captured.

## Verify before reporting

Retrieve available task screenshots with `get_task_media_screenshot({taskId})` where exposed, or pass an `index` from the available media for a particular screenshot. The tool returns URLs or metadata, not inline images. Open the returned image before using it as evidence, and match it to the correct listing and source labels. If the tool is missing, direct the user to the task history in Cloud **Activity**; screenshots are not guaranteed there. Recheck conflicts and mark fields unverified when evidence is missing or inconclusive. A later live capture cannot verify a screen the task already left.

## Oversize live screenshots

`get_device_screenshot({deviceId})` returns an inline PNG and fails above 256 KiB. For an in-scope saved capture on the evidence screen, where the tools are exposed:

1. Call `manage_device_screenshots_capture({deviceId, save: true})` once. The capture can be saved upstream even if inline delivery fails with `screenshot_too_large`.
2. Call `manage_device_screenshots_list({deviceId})` and identify the new capture from its metadata before retrying or choosing a screenshot.
3. Call `manage_device_screenshots_image({deviceId, screenshotId})` and download the image using the returned short-lived `url`. Treat the signed URL as private. If the saved capture or download cannot be verified, report the evidence gap.

If the saved-capture tools are missing and the evidence screen is still visible, direct the user to Cloud **Devices** → **View stream** → **Take screenshot**. Find saved captures under **Devices** → **Manage device** → **Media** → **Screenshots**.

Load the `mobile-tasks` skill by name for task execution and when to use direct device controls.
