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

`type_secret(name, *, package=None, field=None)` uses core's protected action; hooks and recordings see `***`, not the value. It requires a focused editable field and otherwise raises core `NoFocusedInput`. Pass `package` to disambiguate. Operators take `extensions=[vault]`; the caller owns the provider and closes it. For macro replay record the canonical `vault.type_secret` extension call with name, field and optional package references, and pass credentials bound to the same device to the operator. A missing extension raises `MacroMissingExtension` when reached.

Tool compilation is synchronous. For a cloud vault, `await vault.list()` before compiling tools to populate the cached inventory. Re-list and recompile after vault changes.

Pass `credentials=[vault]` to `ScreenProvider` and `ScreenRecording` to mask held values in screen evidence. Password fields are masked even without supplied credentials. Cloud vaults expose only values fetched in that provider session. Matching is exact-string only; partial or reformatted values can leak. Image masking requires a tree with usable bounds, and other sensitive content can remain visible. Direct core `observe()` and `screenshot_bytes()` are intentionally unmasked. Never assume a recording is safe to share.
