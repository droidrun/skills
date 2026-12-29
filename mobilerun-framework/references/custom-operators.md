# Build a custom operator

Implement the framework `Operator` to run a task on the caller's device.

```python
from mobilerun.core.operator import Operator
from mobilerun.core.screen import ScreenProvider
from mobilerun.models.results import ExecutionResult

class TapOperator(Operator):
    async def _execute(self, device, instruction, *, output=None, max_steps=None, timeout=None):
        screen = ScreenProvider(device, resources=self.resources, mask=True)
        await screen.observe()
        await device.tap(10, 20)
        return ExecutionResult(success=True, answer=instruction, device=device.info().id)
```

Call `await TapOperator().do(phone, "tap")`. Pass `tools=[extension]` when selecting an extension. `do()`
preflights the device and selected tools before `_execute`. Use
`self.tools()` and `await self.context()` for compiled tools and extension context.
The example ignores output and execution limits; implement these when needed.

Record with `ActionRecording(phone, extensions=[extension])` or
`ScreenRecording(phone, extensions=[extension], resources=operator.resources, mask=True)`
as an async context manager; call `rec.finish("succeeded")` after success. Both are imported from
`mobilerun.core.runs`. Screen masking is opt-in and has limits; supply in-memory credentials in
`resources=` for held-value masking. Never assume direct device reads are masked.

Register the class under `mobilerun.operators`, with module-level
`PLUGIN_API_VERSION = 1`; it must accept `tools=` alone. The framework CLI runs it with
`mobilerun agent run --operator NAME "goal"`. Its masking flags
cannot be combined with `--operator`: the plugin owns masking and recording.
