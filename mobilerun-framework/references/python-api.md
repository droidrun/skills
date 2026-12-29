# Python devices and screens

Use `LocalDevices` from `mobilerun_core` and `async with await LocalDevices().get("emulator-5554") as phone` for an existing local phone. For an existing cloud phone, open `Devices` with `async with Devices() as devices`, then use `async with await devices.get(device_id) as phone`. Closing the handle only closes its connection. Provisioning is separate, can cost money and requires approval.

Use `await device.aclose()` if managing a handle manually. `device.supports(verb)` checks capabilities. Native reads include `await device.observe(screenshot=True)`, `await device.ui()` and `await device.screenshot_bytes()`; they are not masked.

For indexed, prompt-ready state, use `ScreenProvider(phone).observe()`. Pass the snapshot actually shown to the model to `device.tap_element(snapshot.element(index))`; indices are observation-relative. The view is raw by default. Set `mask=True` and pass `resources=[credential]` with an in-memory credential to replace password and held credential values in UI tree text, descriptions and hints with `***` and black out those regions in screenshots; see [masking limits](credentials.md).

Use core methods for device apps and files. `Workspace` handles account libraries; `Workspace.push_file(file, device, device_path)` needs a full destination filename. `device.install_app(...)` installs on the phone. Manage each handle in its own async context.
