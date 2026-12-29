# Proxies

Core applies proxy values to phones. Framework Connect functions select and purchase account capacity. `ConnectProxyRef` and `HttpProxy` are Core values. Use `socks5_from_url` from `mobilerun.core.proxy` to parse a SOCKS5 URL. Backend support varies. `device.set_proxy(value, replace=True)` replaces existing routing and `device.proxy_status()` reads it. Obtain approval for routing changes.

Open an existing proxy with `await proxies.get(proxy_id)` inside `async with Proxies() as proxies`, using `Proxies` from `mobilerun_core`. Pass the resulting handle in `tools=` for cached status. To allow changing device routing, select `apply_proxy(proxy)` separately from `mobilerun.core.proxy`. Use `select_rotating_proxy("DE")` from the same module to find active residential capacity. With approval, `await purchase_connect_proxy("US", proxy_type="residential")` purchases standard capacity. Use `"dedicated_residential"` for dedicated capacity. Release purchases explicitly with `release_connect_proxy`. Leave borrowed proxies intact and keep proxy credentials out of logs.

The CLI has `proxy countries`, `proxy list`, `proxy create`, `proxy bind`, and `proxy release`. Consult help and confirm paid or destructive actions. `device cloud create --proxy PROXY_ID` requires an existing Connect proxy and may incur phone charges.
