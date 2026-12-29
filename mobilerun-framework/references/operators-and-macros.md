# Operators and macros

Operators take a Core device per call. Use `await operator.do(device, instruction)` for a result or `await operator.run(device=device, task=instruction)` to start a local task, then `await task.wait()`. The caller owns the device and selected resources. Declare extension methods with `@tool` and pass extensions, individual resource handles and callables in `tools=`.

Install the separate `mobilerun-agents` add-on for local LLM execution. Import `MobilerunAgent` from `mobilerun_agents` and construct it with `MobilerunAgent(tools=[phone.tap])` to select the bound tap action or omit `tools` for default actions. Run `mobilerun agent run "Read the battery level" DEVICE --setup NAME` with a configured setup. Use `--operator NAME` to select an installed operator. Local agent runs may send screen data to a model and incur provider charges.

`CloudAgentOperator` from `mobilerun.core.operator` runs hosted tasks and borrows any supplied client. `do` and `expect` accept optional `llm_model`, `vision`, `reasoning` and `execution_timeout`. Run hosted tasks with `mobilerun task run open settings --device DEVICE_ID`. Options include `--model`, `--vision/--no-vision`, `--reasoning/--no-reasoning`, `--timeout`, `--yes` and `--json`. Use `mobilerun task list` to list tasks. Hosted runs may consume credits.

`ActionRecording` records action hooks without owning or wrapping the device. `ScreenRecording` adds before/after evidence and supports `resources=operator.resources, mask=True` with in-memory credentials. Keep device actions out of hooks. Recorders cover authorized extension calls by default. Use `extensions=` to restrict extension recording. Rows use schema 3.

```python
from pathlib import Path
from mobilerun.core.runs import ActionRecording
from mobilerun.macro import MacroOperator, build_macro

async def record_settings(phone):
    async with ActionRecording(phone, runs_dir=Path("runs")) as rec:
        await phone.start_app("com.android.settings")
        rec.finish("succeeded")
    path = build_macro(rec.run_dir / "steps.jsonl", "open-settings")
    return MacroOperator(path)
```

Replay with `await operator.do(phone, "Open Settings")` after restoring the recorded initial screen. Supply the matching extensions and credentials in `MacroOperator(path, tools=[...])` or use `MacroPlayer(phone, extensions=..., resources=...)` for direct replay. `MacroPlayer` validates the file before acting, checks recorded guards and uses recorded coordinates. `mobilerun macro replay --on-mismatch agent NAME DEVICE` enables agent recovery with the add-on. Use `--mask` or `--mask-recording` for the corresponding outputs. Tool arguments and literal typed text can be recorded. Use credential references for replayable protected input and review recorded data before sharing.
