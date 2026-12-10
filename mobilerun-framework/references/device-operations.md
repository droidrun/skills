# Device operations

Native operations use `mobilerun_core.AsyncDevice`. Check `device.supports(verb)` and handle core `UnsupportedOperation`; backends differ. Mutating operations require authorization. Use `await device.tap(x, y)`, `await device.key(name_or_code)`, `await device.type(text)`, and `await device.wait(seconds)`. Swipe and drag durations use `ms=`. Use `device.start_app(app_id, activity=...)`, `device.open_deep_link(url)`, `device.install_app(...)`, `device.push_file(source, device_path)`, and `device.pull_file(device_path)` as supported. A pulled file is bytes; the destination for a push is a full path.

`device.observe()` and `device.screenshot_bytes()` are native, unmasked reads. Use framework screen views for prompt presentation, and framework recording for evidence. Never call device actions from an action hook. See [operators and macros](operators-and-macros.md).
