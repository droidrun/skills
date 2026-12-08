# Proxy selection and verification

Use `connect_list_proxies` for Mobilerun Connect inventory and `proxies_list` for saved configurations when available. If the needed inventory tool is missing, direct the user to [Cloud Proxies](https://cloud.mobilerun.ai/proxies) to check existing proxies. Reuse an existing proxy with the user's approval. `proxies_create` registers a configuration; it does not buy or attach a Connect proxy. If no suitable proxy is available, explain the limitation and follow `account-and-billing`; do not purchase a proxy.

Attach with `configure_device_proxy_connect` when exposed and supported. Otherwise, direct the user to [Cloud Devices](https://cloud.mobilerun.ai/devices) → **Manage device → Network → Proxy**, including for authenticated SOCKS5. Do not ask for proxy secrets in chat. Check attachment with `configure_device_get_proxy_status` if available, or ask the user to verify in the same dashboard panel. Attachment does not verify exit country or IP. Disconnecting with `configure_device_proxy_disconnect` does not cancel billing. Follow `account-and-billing` for cancellation.

**Other tools where exposed:** `connect_list_countries`, `connect_get_proxy`, `connect_ping_proxy`, `proxies_get`.

[Mobilerun docs](https://docs.mobilerun.ai/proxies.md)
