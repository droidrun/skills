# Proxies

Core applies proxy values to phones; framework proxy products select and purchase capacity. Nothing is adopted or applied automatically at connection. `ConnectProxyRef` and `HttpProxy` are core values; supported backends differ. `device.set_proxy(value, replace=True)` replaces an existing proxy; `device.proxy_status()` reads status. Obtain approval for connection changes.

`CloudFixedProxy`, `CloudRotatingProxy`, and `CloudSocks5Proxy` are framework extensions. Construct with `device=phone` for tools; `apply(replace=True)` changes the phone. `await CloudRotatingProxy.select("de")` reuses active capacity and does not buy. Create standard residential capacity with `await CloudRotatingProxy(country="US")` or dedicated residential capacity with `await CloudFixedProxy(country="US")`; creation may cost money. `CloudRotatingProxy("PROXY_ID")` wraps an existing, borrowed proxy. Close releases owned capacity unless `keep=True`; it never releases a borrowed ID or clears the phone's proxy. Keep proxy credentials out of logs.

The CLI has `proxy countries`, `proxy list`, `proxy create`, `proxy bind`, and `proxy release`; consult help and confirm paid or destructive actions. `device cloud create --proxy PROXY_ID` requires an existing Connect proxy and may incur phone charges.
