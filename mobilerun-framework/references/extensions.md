# Build an extension

Expose typed async tools to an operator and record their calls:

```python
from pathlib import Path
from mobilerun.core.extensions import Extension, function
from mobilerun.core.runs import ActionRecording
from mobilerun.macro import MacroOperator, build_macro

class Labels(Extension):
    default_name = "labels"

    @function
    async def lookup(self, name: str) -> str:
        """Return the requested label."""
        return name.upper()

async def record_and_replay(phone):
    labels = Labels()
    async with ActionRecording(phone, runs_dir=Path("runs"), extensions=[labels]) as rec:
        print(await labels.lookup("inbox"))
        rec.finish("succeeded")
    path = build_macro(rec.run_dir / "steps.jsonl", "labels-example")
    return await MacroOperator(extensions=[labels]).do(phone, str(path))
```

The call prints `INBOX` and records a canonical extension call for replay.
`build_macro` publishes a new version. Pass instances to operators with
`extensions=`; `MacroPlayer(phone, extensions=[labels])` also supports replay.
ScreenRecording accepts `extensions=` too. One instance can participate in
only one recording at a time.

The first docstring paragraph is the tool description. Optional `requires`
declares native actions, e.g. `frozenset({"tap"})`; async `context()` can return
public metadata. Use JSON-friendly arguments. Literal `False` and exceptions
mark failure and are omitted from replay. Take vault references or `Secret`,
never raw passwords: secret arguments are not stored and their calls cannot be
replayed. Close extensions you own with `await labels.close()`.
