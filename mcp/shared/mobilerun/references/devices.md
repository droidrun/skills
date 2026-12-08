# Devices, viewer and settings

Use `onboarding` for setup, `device-fleet` for batches, and `account-and-billing` before creating phones. The device tools cover inventory, viewer, lifecycle, basic settings and deletion of saved evidence or traffic sessions.

**Tools where exposed:**

- Inventory, readiness and viewer: `list_devices`, `get_device`, `manage_device_count`, `manage_device_wait_ready`, `open_device_stream`, `platform_catalog_models`, `platform_catalog_timezones`.
- Lifecycle: `create_device`, `manage_device_resume`, `manage_device_stop`, `manage_device_reboot`, `manage_device_reset`, `terminate_device`.
- Settings: `configure_device_get_language`, `configure_device_set_language`, `configure_device_get_timezone`, `configure_device_set_timezone`, `configure_device_get_time`, `configure_device_get_overlay`, `configure_device_set_overlay`.
- UI and media: `get_device_ui_state`, `get_device_screenshot`, `manage_device_screenshots_capture`, `manage_device_screenshots_list`, `manage_device_screenshots_image`, `manage_device_screenshots_delete`, `manage_device_recordings_delete`, `manage_device_traffic_sessions_delete`.

[Cloud Devices](https://cloud.mobilerun.ai/devices) · [Mobilerun docs](https://docs.mobilerun.ai/cloud-devices.md)
