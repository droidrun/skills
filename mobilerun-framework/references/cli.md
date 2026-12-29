# CLI

Run `mobilerun COMMAND --help` for current arguments and confirmations. Regular device commands select an explicit device first, then `ANDROID_SERIAL` when the kind is unspecified or Android, then the saved default, then interactive discovery. `task run` ignores `ANDROID_SERIAL` and the saved default; it requires `--device` non-interactively or prompts for a cloud device interactively. `mobilerun device set-default` saves a default and `device unset-default` clears it. `device list` and `device setup` need ADB on `PATH` for local Android; on macOS Android Studio commonly installs it in `~/Library/Android/sdk/platform-tools`.

Common commands: `device list`, `device setup DEVICE`, `device input tap 200 200 DEVICE`, `device screen ui`, `macro list`, `macro replay`, `proxy countries`, `workspace current`, `webhook --help`, `credentials --help` and `account --help`.

`mobilerun plugins list --check` imports and runs installed plugin code; use it only with trusted plugins.

With the agent add-on installed, `agent run` and `macro replay --on-mismatch agent` use raw screens by default. `--mask` protects model input and `--mask-recording` protects full screen recordings (use `--full-evidence` on `agent run`). Each replaces password and values of selected in-memory credentials in UI tree text, descriptions and hints with `***` and blacks out those screenshot regions. See [masking limits](credentials.md).

`mobilerun device cloud create --proxy PROXY_ID --name "My phone" --yes` creates a cloud phone and can incur charges. `number create --plan` and `mailbox create --plan` accept `included`, `included_only`, and `rent`; omitted uses the server default. `included` uses the included allowance first; a payment link appears when payment is needed. Even `--plan included_only` requires `--yes` non-interactively. Paid confirmations default to Yes interactively; destructive confirmations default to No. API key scope controls access. Obtain approval before purchases or destructive actions; `--yes` only skips the applicable confirmation. Never release a borrowed resource.
