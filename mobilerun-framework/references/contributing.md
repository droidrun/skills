# Contributing and migration

Read the framework's `AGENTS.md` and the target package README before changing code. Native device behavior belongs in `mobilerun-core`; framework operators, recording, screens and account resources belong in framework core. Features own their CLI and must not be imported by shared packages. Use public core APIs and fakes in unit tests. Paid smoke tests and cloud operations require approval.

Migration: use `AsyncMobilerun` / `AsyncDevice` from `mobilerun_core` rather than retired framework device classes. Use `ActionRecording` or `ScreenRecording` instead of `RecordingDevice`; call `operator.do(device, ...)` rather than a device task method; provide extensions on the operator. Use `type_secret` with a device-bound credential provider rather than `type_field`. Use core `device.type`, `device.key`, `device.observe`, and `device.screenshot_bytes`. See the framework `CHANGELOG.md` for the complete migration table.

For CLI device commands use decorators from `mobilerun.cli.devices.base.device` to receive core handles and retain the approval gate. Update package documentation, run offline unit tests and the repo's lint, format and type checks. Avoid logging secrets.
