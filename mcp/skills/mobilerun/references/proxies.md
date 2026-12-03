# Proxy selection and verification

Use `connect_list_proxies` for Mobilerun Connect inventory and `proxies_list` for saved configurations. Reuse an approved proxy where suitable. `proxies_create` registers a configuration; it does not buy or attach a Connect proxy. `connect_buy_proxy` can charge immediately; follow `account-and-billing` before calling it. If needed, use [Cloud Proxies](https://cloud.mobilerun.ai/proxies) → **Buy proxy** and have the user review and approve the cost there.

Attach with `configure_device_proxy_connect` when exposed and supported. Use [Cloud Devices](https://cloud.mobilerun.ai/devices) → **Manage device → Network → Proxy** otherwise, including for authenticated SOCKS5. Do not ask for proxy secrets in chat. Check `configure_device_get_proxy_status` for attachment; it does not verify exit country or IP. Disconnecting with `configure_device_proxy_disconnect` does not cancel billing. Follow `account-and-billing` for cancellation.

**Other tools where exposed:** `connect_list_countries`, `connect_get_proxy`, `connect_ping_proxy`, `proxies_get`.

[Mobilerun docs](https://docs.mobilerun.ai/proxies.md)
