---
name: mobilerun-framework
description: Use when writing Python against mobilerun, using its CLI, controlling local or cloud devices, recording macros, adding framework features, or migrating droidrun imports.
---

# Mobilerun framework

Mobilerun adds operators, extensions, screen views, recording, macros and a CLI to `mobilerun-core`. Native device lifecycle and actions belong to `mobilerun_core`; LLM execution belongs to the separate `mobilerun-agents` add-on. Python 3.11–3.13: `pip install mobilerun`.

```python
import asyncio
from mobilerun_core import AsyncMobilerun

async def main():
    async with AsyncMobilerun() as run:
        phone = await run.connect("emulator-5554", backend="local-android-adb")
        await phone.start_app("com.android.settings")
        await phone.key("home")

asyncio.run(main())
```

Local Android needs ADB and Portal. Cloud actions and LLM calls can incur charges: obtain approval. Closing a connected phone does not terminate a borrowed cloud resource. Explicitly manage resources you create.

## Essentials

- Use `device.supports(verb)` and core errors; methods do not imply backend support. Use `await device.wait(seconds)` in recorded flows.
- Use `ScreenProvider` for agent-ready observations; use `ActionRecording` or `ScreenRecording` on the original device. `MacroPlayer` is the single replay engine; `MacroOperator` uses it.
- API key scope determines cloud access. Number and mailbox creation accept `billing_preference="included"`, `"included_only"`, or `"rent"`; omission uses the server default. `included` can rent. Client billing modes no longer exist.
- Client validation checks IDs, unknown keys and basic types; API-owned limits and formats are server-validated. Surface the server's 400/422 reason. Core normalizes country case.
- Pass extensions to operators explicitly; credentials used for typing need `device=phone`. Cloud tasks use cloud vault references, not local secret values.
- Credential values use core `Secret`. Screen views and recordings are raw by default. Set `mask=True` on `ScreenProvider` or `ScreenRecording` independently to replace password and held credential values in UI tree text, descriptions and hints with `***` and black out those regions in screenshots. Pass credential providers in `extensions=`. Direct core reads are not masked. See [credentials](references/credentials.md) for limitations.
- The framework emits no telemetry by itself. The agent add-on sends `run_started` (including the raw goal and settings), `app_visited`, and `run_finished`. Set `DO_NOT_TRACK=1` to opt out.

## CLI

Use `mobilerun device list`, `device set-default`, `device unset-default`, `device setup`, `device input tap`, `device screen ui`, `macro replay`, `proxy countries`, and `workspace current`. `device cloud create --proxy PROXY_ID` creates a chargeable phone. Number and mailbox `--plan` use the three API values above. Run each command with `--help`; confirmation and ownership still matter. If local discovery or setup cannot find ADB, add Android SDK `platform-tools` to `PATH`.

## References

- [Custom operators](references/custom-operators.md), [extensions](references/extensions.md), [plugins](references/plugins.md), [agent memory](references/agent-memory.md)

- [Architecture](references/architecture.md), [Python devices](references/python-api.md), [device operations](references/device-operations.md)
- [Operators and macros](references/operators-and-macros.md), [credentials](references/credentials.md), [resources](references/resources-and-billing.md)
- [Proxies](references/proxies.md), [payments](references/payments.md), [webhooks](references/webhooks.md)
- [CLI](references/cli.md), [errors and configuration](references/errors-and-config.md), [contributing](references/contributing.md)
