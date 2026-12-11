# Credentials

`DictCredentials`, `EnvCredentials`, `FileCredentials`, and `CloudCredentials` implement `CredentialProvider` from `mobilerun.core.credentials`. Credential field values are core `Secret` objects; do not log or serialize them. Protect local credential files (`chmod 600`). Cloud tasks use `CloudCredentials` vault references, not local providers or secret values.

```python
from mobilerun.core.credentials import FileCredentials

# phone is connected and an editable input is focused.
vault = FileCredentials("credentials.yaml", device=phone)
try:
    await vault.type_secret("github", field="password")
finally:
    await vault.close()
```

`type_secret(name, *, package=None, field=None, unscoped=False)` uses core's protected action; hooks see `***`, not the value. It requires a focused editable field and a device supporting `type_secret` (Android Portal only in core 2.0.0); provider calls report failures as `ToolInvocationError`. Empty credential fields are skipped. Pass `package` or `unscoped=True` to disambiguate. Operators take `extensions=[vault]`; the caller owns the provider and closes it. A recorder passed `extensions=[vault]` automatically records the canonical `vault.type_secret` call with references, not values. Supply the vault bound to the replay device to the player or operator; a missing extension raises `MacroMissingExtension` in preflight before any device action, unless a `run_step` handler is supplied. In that case the playback callable raises it at the step needing the extension.

Tool compilation is synchronous. For a cloud vault, `await vault.list()` before compiling tools to populate the cached inventory. Re-list and recompile after vault changes.

Screen views and recordings are raw by default. Set `mask=True` on `ScreenProvider` or `ScreenRecording` independently to replace password and held credential values in UI tree text, descriptions and hints with `***` and black out those regions in screenshots. Pass credential providers in `extensions=`. Cloud vaults expose only values fetched in that provider session. Matching is exact-string only; partial or reformatted values can leak. When masking is enabled, screenshots are withheld if the tree is unavailable or a sensitive region has unusable bounds. The tree and screenshot are separate device reads, so other sensitive content can still appear. Raw tap targets (for example `snapshot.element(i).text`) are not masked. Direct core `observe()` and `screenshot_bytes()` are intentionally unmasked. Never assume a recording is safe to share.
