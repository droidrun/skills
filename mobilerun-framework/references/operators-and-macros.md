# Operators and macros

Operators accept a device per call: `await operator.do(device, instruction)` or `await operator.expect(device, condition)`. Construct with `extensions=[...]`; the caller owns extensions. `CloudTaskOperator` handles hosted tasks, which may consume credits. Local LLM operators live in the separate add-on. `@function` declares extension tools.

`ActionRecording(phone)` records action hooks without owning or wrapping the device; `ScreenRecording(phone, credentials=[vault])` adds before/after evidence and masks supplied values subject to [limitations](credentials.md). Drive one recorded phone from one task at a time; hooks must not invoke device actions. `rec.finish("succeeded")` finalizes the run. Use `rec.extension_call(name, args)` to group a tool call and its nested actions. Rows use schema 3; re-record older runs.

Direct `type_secret` action rows are not replayable. To record credential entry for replay, call the provider within a canonical extension scope:

```python
async with rec.extension_call("vault.type_secret", {"name": "login"}):
    await vault.type_secret("login")
```

`build_macro(Path("/path/to/run/steps.jsonl"), "open-settings")` creates a versioned macro from successful replayable rows. `await MacroOperator().do(device, str(path))` replays it. `MacroPlayer` is the single replay engine, including operator and agent handoff paths. It validates the whole file before acting, checks present guards, and uses recorded coordinates. Reset to the recorded initial screen. Extension calls retain references, not secret values; supply the matching extensions at replay. Missing extensions raise `MacroMissingExtension` when the selected row is reached. Literal typed text is stored as supplied. Review recordings and omissions before sharing or replaying; paid SMS needs approval.
