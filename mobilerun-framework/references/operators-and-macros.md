# Operators and macros

Operators accept a device per call: `await operator.do(device, instruction)` or `await operator.expect(device, condition)`. Construct with `extensions=[...]`; the caller owns extensions. `CloudTaskOperator` handles hosted tasks, which may consume credits. Local LLM operators live in the separate add-on. `@function` declares extension tools.

`ActionRecording(phone, runs_dir=..., extensions=[vault])` records action hooks without owning or wrapping the device; `ScreenRecording` accepts the same arguments and adds raw before/after evidence by default. Set `mask=True` to replace password and held credential values in UI tree text, descriptions and hints with `***` and black out those regions in screenshots; see [limitations](credentials.md). Drive one recorded phone from one task at a time; hooks must not invoke device actions. `rec.finish("succeeded")` finalizes the run. Authorized `@function` calls on passed extensions are automatically recorded as one `extension_call` row, folding in nested calls and actions. Rows use schema 3; re-record older runs.

Direct `type_secret` action rows are not replayable. Pass the vault to the recorder and call it normally:

```python
from pathlib import Path
from mobilerun.core.runs import ActionRecording

# vault is bound to phone; the editable field is focused.
async with ActionRecording(phone, runs_dir=Path("runs"), extensions=[vault]) as rec:
    await vault.type_secret("login")
    rec.finish("succeeded")
```

Tool arguments are recorded. Accept vault references or `Secret`, never raw passwords. A `Secret` argument cannot be serialized, so its value is not written and the call is omitted when building the macro.

`build_macro(Path("/path/to/run/steps.jsonl"), "open-settings")` creates a versioned macro from successful replayable rows. `await MacroOperator(extensions=[vault]).do(phone, str(path))` replays it; alternatively use `MacroPlayer(phone, extensions=[vault])`. `MacroPlayer` is the single replay engine, including operator and agent handoff paths. It validates the whole file before acting, checks present guards, and uses recorded coordinates. Reset to the recorded initial screen. Supply matching extensions bound to the replay device; missing extensions raise `MacroMissingExtension` when the selected row is reached. Literal typed text is stored as supplied. Review recordings and omissions before sharing or replaying; paid SMS needs approval.
