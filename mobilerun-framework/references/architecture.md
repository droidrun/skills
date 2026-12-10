# Architecture

`mobilerun_core` owns native device lifecycle, actions, observations, capabilities and action hooks. Framework core owns operators, extensions, credentials, account resources, screen projection and recording. Cloud SDK access belongs in clients. Optional macro, MCP and skills packages are independent; shared packages do not import features, and features do not import each other or the agent add-on. CLI features register entry points. LLM execution is supplied by the separate `mobilerun-agents` package.

Operators receive an `AsyncDevice` per call and extensions at construction. Extensions are owned by the caller. Account adapters are bound clients, not the former module-level free functions. For detailed boundaries and current exports consult the framework's `AGENTS.md`, `mobilerun/README.md`, and topic package READMEs.
