# Proxies

The framework selects and buys Connect capacity. `mobilerun_core` applies
and verifies proxy bindings on a phone. Connecting to an existing phone does
not change its proxy.

## Devices

```python
from typing import Any

from mobilerun_core import AsyncMobilerun, ConnectProxyRef, HitlDenied


def approve_proxy_switch(action: str, args: dict[str, Any]) -> None:
    """Approve only the proxy switch; deny every other gated action."""
    if action != "device.set_proxy":
        raise HitlDenied(action, reason="not part of this proxy switch")


async def switch_existing(device_id: str, proxy_id: str) -> None:
    async with AsyncMobilerun(hitl_gate=approve_proxy_switch) as run:
        async with await run.connect(device_id, backend="cloud") as phone:
            await phone.set_proxy(ConnectProxyRef(proxy_id), replace=True)
            status = await phone.proxy_status()
            print(status.connected, status.protocol)
```

Changing an existing proxy requires approval; `replace=True` does not replace
the approval gate. Without `hitl_gate=`, `AsyncMobilerun` denies every gated
action and `set_proxy` raises `HitlDenied`. A gate approves by returning `None`
or `True`; ask the user before approving in real code. The phone and proxy in this example are borrowed. Closing
the phone does not terminate it or release proxy capacity.

- **New cloud phone (may charge):** use `await run.create_cloud(proxy=ConnectProxyRef(proxy_id), plan="minute")` and a `hitl_gate` that approves `device.create_cloud`. The factory requires an existing Connect ID. The owned minute phone terminates at close unless `keep=True`.
- **Cloud SOCKS5:** use `CloudSocks5Proxy.from_url(...)` and pass its `as_device_proxy()` value to `phone.set_proxy(...)`. Never put credentials in source or logs.
- **Android HTTP:** use `await phone.set_proxy(HttpProxy(host, port))` on a supported ADB device. `await phone.clear_proxy()` clears an Android proxy. Cloud policy does not support standalone clear; switch to another value instead.
- **Operator tools:** construct `CloudFixedProxy(ConnectProxyRef(proxy_id), device=phone)` and pass it as an operator extension. It exposes `apply(replace=True)`, `status()` and `clear()`; support still depends on the device. There is no device extension registry or `bind()` step.

## Connect capacity

Use the following functions from `mobilerun.core.proxy` for credential-free
account results. These are separate from `phone.proxy_status()`, which
describes the current binding. For raw SDK responses and individual pages, use
the bound `Proxies` adapter from `mobilerun.clients.cloud.resources.proxies` and call
its `list`, `retrieve`, `buy` or `cancel` method.

| Operation | Effect |
| --- | --- |
| `list_connect_proxies(billing="no_commerce")` | Async iteration over catalogue products. |
| `await get_connect_proxy(proxy_id)` | Read one product. |
| `await CloudRotatingProxy.select("US")` | Reuse active residential capacity; never buys. |
| `await purchase_connect_proxy("US", billing="paid")` | **Paid:** buy persistent capacity; use the returned `ref` for a binding. May raise `PaymentRequired`. |
| `await release_connect_proxy(proxy_id)` | **Destructive:** explicitly cancel persistent capacity. Can disconnect phones using it. |

`CloudFixedProxy.purchase(...)` and `CloudRotatingProxy.purchase(...)` also
require paid billing; they return owned products that release on `close()`.
Closing a product selected or constructed from an existing ID does not release
it. Restore a phone's original binding before releasing a temporary replacement.
See [payments](payments.md) for handling checkout.

## CLI

`mobilerun proxy list --billing no_commerce` and `mobilerun proxy status PROXY_ID --billing no_commerce` inspect existing capacity. `mobilerun proxy bind PROXY_ID DEVICE_ID --force --billing no_commerce` changes a phone's connection without buying a proxy. **Paid:** `mobilerun proxy buy --country US --type dedicated_residential --billing paid` purchases capacity and may require checkout. `mobilerun proxy release PROXY_ID` is destructive; get explicit approval first.
