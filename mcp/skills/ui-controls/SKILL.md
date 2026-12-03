---
name: ui-controls
description: Use when a Mobilerun task needs a precise slider or SeekBar value, must replace text in a specific field, or gets the wrong category from an ambiguous search.
---

# Precise UI controls

Put the target, verification step, and stopping point in the `run_task` goal. Apply the same checks to direct device actions when appropriate. If the needed controls are not exposed, direct the user to Cloud **Devices** → **View stream** for manual control. Load the `mobile-tasks` skill by name for task execution and when to use direct controls.

## Set a slider or SeekBar

1. Prefer a numeric input for the same setting when available. Otherwise, read the slider's displayed minimum, maximum, current value, and step if shown. Read the track endpoints from UI state when it exposes the geometry. The compact MCP `get_device_ui_state({deviceId})` gives node centers (`xy`), not element bounds; use a screenshot to locate the track ends and thumb if needed. Do not treat the whole screen or the control's tap center as the track.
2. For a linear slider, compute `fraction = (target - min) / (max - min)`. Move that fraction of the way from the minimum endpoint toward the maximum endpoint, respecting direction and visible step positions. For a 0–50 km track, 30 km is 60% of the way from minimum to maximum. Tap once at that position, or drag once from the current thumb if the control needs a drag. If range or geometry is unclear, stop rather than guessing.
3. Read back the displayed value and unit. If it differs, make one correction using the observed value and available geometry, then read it back again. If the target was not reached, report the last verified value or say the value could not be verified. Do not keep trying coordinates.

## Replace text in the intended field

1. Name the screen and field label in the goal. Identify it by label and resource ID when available, tap it, then verify the same field has focus before clearing or typing. A visible keyboard alone does not prove which field is focused. For direct actions, `get_device_ui_state` may expose `focused.resourceId` or a node with a `focused` flag.
2. To replace text, use the app's **Select all** and delete, or use `device_action_keyboard_clear({deviceId})` when doing direct control and the tool is exposed. Verify the intended field is empty before typing. `device_action_keyboard_write` with `clear: true` is not proof of an empty field, especially with a mid-text cursor. If UI state masks the focused value, verify using the visible field or its empty placeholder for non-secret text; do not treat masked or absent text as empty.
3. Type only after confirming focus and emptiness. Read back the resulting non-secret value in that same field. Stop if it cannot be verified. For password entry, load `secure-credentials` instead of trying to read back the secret.

## Search in the right category

In the goal, specify the app's category or filter as well as the keyword: for example, search for “stand” in **Electronics → Computer accessories**. Apply the filter before searching if the app allows it; otherwise filter the results immediately afterward. Verify the selected category or filter chip before using the results. If the category cannot be verified, report that rather than presenting broad matches as filtered results.
