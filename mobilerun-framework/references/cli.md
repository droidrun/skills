# CLI

Run `mobilerun COMMAND --help` for current arguments and confirmations. Device selection uses an explicit device first, then `ANDROID_SERIAL` when the kind is unspecified or Android, then the saved default, then discovery. `mobilerun device set-default` saves a default and `device unset-default` clears it. `device list` and `device setup` need ADB on `PATH` for local Android; on macOS Android Studio commonly installs it in `~/Library/Android/sdk/platform-tools`.

Common commands: `device list`, `device setup DEVICE`, `device input tap 200 200 DEVICE`, `device screen ui`, `macro list`, `macro replay`, `proxy countries`, `workspace current`, `webhook --help`, `credentials --help` and `account --help`.

`mobilerun device cloud create --proxy PROXY_ID --name "My phone" --yes` creates a cloud phone and can incur charges. `number create --plan` and `mailbox create --plan` accept `included`, `included_only`, and `rent`; omitted uses the server default. `included` may rent. API key scope controls access. Obtain approval before purchases or destructive actions; `--yes` only skips the applicable confirmation. Never release a borrowed resource.
