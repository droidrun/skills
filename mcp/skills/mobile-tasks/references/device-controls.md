# Device preparation and low-level controls

## Tool-intent map

| Intent | Tool examples, where exposed |
| --- | --- |
| Find devices | `list_devices`, `get_device` |
| Device lifecycle | `manage_device_resume`, `manage_device_stop`, `manage_device_reboot`, `manage_device_reset`, `terminate_device` |
| Apps | [App installation](#app-installation); `manage_device_apps_start` for launch |
| Observe and act | UI state or screenshot tools; `device_action_tap`, `device_action_swipe`, keyboard and global-action tools |
| Agent execution | `run_task`, `get_task_status`, `get_task_summary`, `send_task_message`, `stop_task` |
| Live evidence | `get_device_screenshot` where permitted; see `grounded-extraction` |

Available Android and iOS actions vary by device platform, deployment and profile. Cloud iOS devices cannot be stopped or resumed. Verify that each operation is exposed before calling it. If an operation is unavailable, report it. For app installs, follow the procedure below; for other operations, offer an exposed alternative. Do not bypass restrictions or pass REST options through an MCP tool.

## Wait for readiness

If exposed, poll `get_device` at a reasonable interval until `ready` before interacting, for at most 5 minutes or 10 calls, whichever comes first (or a shorter host limit). Stop immediately on `terminated`. A device can remain `stopped` after resume is acknowledged; continue polling within the budget after a successful resume. Otherwise stop on `stopped`. `maintenance` and `unknown` may be temporary, but stop when the budget expires. If `get_device` is missing, use only a device reported as ready by an exposed operation. If not ready, report the device ID and last verified state.

## App installation

Install apps only through exposed Mobilerun MCP tools. Do not open or use the on-device Google Play Store or Apple App Store, or use Chrome or any browser to install apps. No APK downloads, web stores, or sideloading, through a task or manual steps.

Include this in every task goal: “Do not install apps yourself: no app store, no browser downloads, and no sideloading. If an app is missing, stop and report which app.”

For an in-scope app install, use the exposed Mobilerun tools before running the task:

1. Check `list_apps_on_device({deviceId})`. If the app is already installed, use it; don't reinstall it.
2. Search the Mobilerun catalog with `store_search({query, platform})`. Check the app name and identifier. If more results are available, refine the query before concluding the app is missing.
3. If available, call `manage_device_apps_install` with `deviceId` and either the Android `packageName` or the iOS `bundleId`. `install_requested` is not proof of installation. Check `manage_device_apps_list_installs` if exposed and verify with `list_apps_on_device` before reporting success.
4. If the app is missing from the catalog, a required tool is unavailable, or installation fails, explain the blocker, offer `request_app` if the search confirms the app is missing and the tool is exposed, and stop. Do not offer another install route. If `request_app` is not available or does not apply, say why.

Confirm with the user before uninstalling an app because local data may be removed.

## Direct control: observe → act → observe

1. Obtain UI state or a screenshot; identify the app and target. Paginate or filter long UI trees where available.
2. Tap a visible target, swipe, type into the focused field, or navigate; stay in scope.
3. Observe again and verify the expected state before acting. Report the visible result, not merely a tap. If a control is absent, refresh and navigate rather than repeatedly guessing coordinates.
