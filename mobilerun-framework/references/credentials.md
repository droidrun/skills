# Credentials

Select a single Core credential from a collection and pass it in an operator's `tools=`. Use `DictCredentials`, `EnvCredentials`, or `FileCredentials` from `mobilerun_core.domains` for local inputs. Use `Credentials` from `mobilerun_core` for cloud vault references, looked up by owner UUID. Protect credential files (`chmod 600 credentials.yaml`). Field values are Core `Secret` objects. Keep them out of logs, prompts and serialized data.

```python
from mobilerun.core.operator import Operator
from mobilerun.core.runs import ScreenRecording
from mobilerun_core.domains import EnvCredentials

async def enter_password(phone):
    # Set MOBILERUN_SECRET_login and focus an editable field first.
    credential = await EnvCredentials().get("/login")
    operator = Operator(tools=[credential])
    operator.preflight(phone)
    (operation,) = operator.tools()
    async with ScreenRecording(phone, resources=operator.resources, mask=True) as rec:
        await operation.invoke({"id": credential.id, "field": "password"})
        rec.finish("succeeded")
```

The `credential_type_field` tool uses the selected ID and a known field. Core reads the value at dispatch and checks the foreground app and input focus. Use `type_credential(phone, credential, "password")` from `mobilerun_core.domains` for direct use. To find IDs, iterate `collection.list()` asynchronously. Keep the collection alive while using its credential. Hosted tasks accept selected cloud credentials and submit their names grouped by package.

Views and recordings are raw by default. Set `mask=True` independently on `ScreenProvider` and `ScreenRecording` and pass the same credentials in `resources=`. Masking requires values in memory from `DictCredentials` or `EnvCredentials` and refuses file and cloud credentials before capture. It replaces password fields and exact credential matches in tree text, descriptions and hints with `***` and blacks out corresponding screenshot regions. Partial or transformed values can remain visible. Screenshots are withheld if the tree is unavailable or a sensitive region has unusable bounds. Direct Core reads and raw tap targets can still expose secrets.
