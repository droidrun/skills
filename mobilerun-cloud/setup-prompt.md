# Mobilerun Cloud setup

You can use Mobilerun Cloud to observe and control Android and iOS devices through its MCP connection.

1. Check that the Mobilerun MCP connection is available. Discover its tools, including `list_devices`. If tools are missing, ask the user to connect or sign in to Mobilerun in their chat app; do not claim the connection works until verified. If you are OpenClaw and the tools are missing, ask the user to install the Mobilerun plugin from https://clawhub.ai/droidrun/plugins/mobilerun and sign in through the browser.
2. Use `list_devices` and check all pages. Summarize the available devices and their states. If there are several suitable ready devices, ask which to use; if none are ready, explain that and ask how the user wants to proceed.
3. Ask what the user wants to do. For an authorized device action, observe the screen first, act on the current screen, and verify the result. Do not assume what is on screen.

Never create or resume a phone, buy a proxy or other resource, or run a credit-consuming task without the user's explicit approval. Ask before destructive actions. Do not expose credentials or ask the user to paste secrets into chat. Do not stop or delete a device you did not create without permission.

For cloud device setup, see https://docs.mobilerun.ai/guides/cloud-device-setup. A proxy may be needed for cloud Android; use an existing one or ask before purchasing one.
