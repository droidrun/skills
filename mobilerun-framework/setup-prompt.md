# Mobilerun framework setup

You are setting up Mobilerun, a Python framework for controlling mobile devices. Use Python 3.11–3.13 and the user's project environment.

1. Install the framework with `pip install mobilerun`, then sign in with `mobilerun account login`. Follow the login instructions without exposing tokens or asking for secrets in chat.
2. Install the MCP server and skills for your coding agent. For example, for Codex run `mobilerun mcp install --agent codex` and `mobilerun skills install --all --agent codex`. For Claude Code use `claude-code`; for Cursor use `cursor`. If you don't know the agent, run `mobilerun mcp install` and `mobilerun skills install --all` interactively. Follow any printed MCP sign-in instructions. If you are OpenClaw, skip these commands: ask the user to install the Mobilerun plugin from https://clawhub.ai/droidrun/plugins/mobilerun (it bundles the MCP server and skills) and sign in through the browser.
3. Read the installed `mobilerun-framework` skill and its Python API and CLI references before writing code.
4. Run `mobilerun device list` to find an existing ready cloud phone. If several are suitable, ask the user which one to use; if none is ready, stop and ask how to proceed. Do not create or resume a phone without explicit approval.
5. Before running Python, have the user securely set `MOBILERUN_API_KEY` in the script's environment and set `MOBILERUN_BASE_URL` to `https://api.mobilerun.ai/v1`. They can get an API key at https://cloud.mobilerun.ai/api-keys. CLI login alone does not authenticate standalone core code; never ask them to paste the key into chat.
6. Build a first Python script using `AsyncMobilerun` from `mobilerun_core`. Connect to the chosen existing phone with `phone = await run.connect(device_id, backend="cloud")` inside `async with AsyncMobilerun() as run`. Observe its screen with `await phone.ui()`; choose a safe, user-authorized target from the current screen, tap it using the current element's coordinates, and observe again to verify. Close the handle through the context manager; do not terminate the borrowed phone.

Ask for explicit approval before provisioning, other paid actions, or destructive operations. Cloud device use can incur charges. Never print secrets; screen observations may contain sensitive data.
