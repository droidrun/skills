# Build a custom operator

Implement the framework `Operator` to run a task on the caller's device.

```python
from mobilerun.core.operator import Operator
from mobilerun.core.screen import ScreenProvider
from mobilerun.models.results import ExecutionResult

class TapOperator(Operator):
    async def _execute(self, device, instruction, *, output=None, max_steps=None, timeout=None):
        screen = ScreenProvider(device, extensions=self.extensions, mask=True)
        await screen.observe()
        await device.tap(10, 20)
        return ExecutionResult(success=True, answer=instruction, device=device.info().device_id)
```

Call `await TapOperator(extensions=[extension]).do(phone, "tap")`. `do()`
preflights the device and borrowed extensions before `_execute`. Use
`self.tools()` and `await self.context()` for extension tools and context.
The example ignores output and execution limits; implement these when needed.

Record with `ActionRecording(phone, extensions=[extension])` or
`ScreenRecording(phone, extensions=[extension], mask=True)` as an async context
manager; call `rec.finish("succeeded")` after success. Both are imported from
`mobilerun.core.runs`. Screen masking is opt-in and has limits; pass credential
extensions for held-value masking. Never assume direct device reads are masked.

Register the class under `mobilerun.operators`, with module-level
`PLUGIN_API_VERSION = 1`; it must accept `extensions=` alone. The add-on can
run it with `mobilerun agent run --operator NAME "goal"`. Its masking flags
cannot be combined with `--operator`: the plugin owns masking and recording.
