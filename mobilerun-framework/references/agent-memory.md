# Add memory to an agent

The separate `mobilerun-agents` add-on uses run-local LlamaIndex memory. Extend
an existing run with a `StateBlock` factory, registered under
`mobilerun.memory_blocks` or passed to `MobilerunAgent(memory_blocks={...})` or
`PlanningOperator(memory_blocks={...})`. Enable the name in the desired role's
`memory.executor.blocks` or `memory.planner.blocks` in `agents.yaml`. The list
replaces that role's defaults. The add-on's `agent/memory/README.md` contains a
complete factory and config example.

For an installed entry point, declare `PLUGIN_API_VERSION = 1` in its module;
loading the factory imports that module and runs its import-time code.

Blocks add rendered context, not a custom storage backend. No public backend
plugin interface is exposed. Memory uses private in-memory SQLite by default;
planning children get fresh executor memory. Do not render secrets.
