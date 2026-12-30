# Errors, configuration and telemetry

Native device errors come from `mobilerun_core`; unsupported operations raise core `UnsupportedOperation`, and protected input without an editable focus raises core `NoFocusedInput`. Framework cloud errors distinguish authentication, permissions, missing resources, validation, transport and checkout. Invalid local parameters raise `InvalidParameter`; API 400/422 responses can carry a server-provided reason, truncated to 300 characters. Do not blindly retry mutations or log secrets.

Client checks cover IDs, unknown keys and basic types. API limits, formats and enum values are server-owned; country case is normalized by core. API key scope determines access. No client-side billing mode or environment variable is available.

`mobilerun.telemetry` provides best-effort PostHog capture; the CLI emits `cli_device_connected` with platform and backend after a successful device command, at most once per day. The agent add-on emits `run_started` with settings and the task length, `app_visited`, `run_finished`, and `run_setup_failed`. Add-ons before 0.2.4 send the raw task goal. `DO_NOT_TRACK=1` opts out. Never put secrets into diagnostic output or telemetry.
