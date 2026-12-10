# Python devices and screens

Use `AsyncMobilerun` from `mobilerun_core` as the async context for devices. `run.connect("emulator-5554", backend="local-android-adb")` connects an existing local phone. Use `run.connect(...)` for existing cloud or remote sessions; creating a cloud phone uses `run.create_cloud(...)`, an explicit Connect proxy, plan and approval gate. Creation can cost money. A connected cloud phone is borrowed, not terminated on close; a created phone's lifecycle is different. See the framework changelog and core documentation for current signatures.

Use `await device.aclose()` if managing a handle manually. `device.supports(verb)` checks capabilities. Native reads include `await device.observe(screenshot=True)`, `await device.ui()` and `await device.screenshot_bytes()`; they are not masked.

For indexed, prompt-ready state, use `ScreenProvider(phone).observe()`. Pass the snapshot actually shown to the model to `device.tap_element(snapshot.element(index))`; indices are observation-relative. The view is raw by default. Set `mask=True` and pass `extensions=[vault]` to replace password and held credential values in UI tree text, descriptions and hints with `***` and black out those regions in screenshots; see [masking limits](credentials.md).

Use core methods for device apps and files. `Workspace` handles account libraries; `Workspace.push_file(file, device, device_path)` needs a full destination filename. `device.install_app(...)` installs on the phone. Manage each handle directly; the former device pool and wrappers have no drop-in replacements.
