# Proxies

Core applies proxy values to phones; framework proxy products select and purchase capacity. Nothing is adopted or applied automatically at connection. `ConnectProxyRef` and `HttpProxy` are core values; supported backends differ. `device.set_proxy(value, replace=True)` replaces an existing proxy; `device.proxy_status()` reads status. Obtain approval for connection changes.

`CloudFixedProxy`, `CloudRotatingProxy`, and `CloudSocks5Proxy` are framework extensions. Construct with `device=phone` for tools; `apply(replace=True)` changes the phone. `CloudRotatingProxy.select("de")` reuses active capacity and does not buy. Explicit `purchase(...)` may cost money and returns an owned product; close it to release the purchase. Closing does not release a borrowed ID or clear a phone. Keep proxy credentials out of logs.

The CLI has `proxy countries`, `proxy list`, `proxy buy`, `proxy bind`, and `proxy release`; consult help and confirm paid or destructive actions. `device cloud create --proxy PROXY_ID` requires an existing Connect proxy and may incur phone charges.
