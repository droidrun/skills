# Architecture

`mobilerun_core` owns native device handles, actions, observations, capabilities, action hooks and resource collections. Framework core owns operators, extensions, account workflows, screen projection and recording. Cloud SDK access belongs in clients. Optional macro, MCP and skills packages are independent; shared packages do not import features, and features do not import each other or the agent add-on. CLI features register entry points. LLM execution is supplied by the separate `mobilerun-agents` package.

Operators receive a Core `Device` per call and selected tools and resources at construction. The caller owns the device and resources. For detailed boundaries and current exports consult the framework's `AGENTS.md`, `mobilerun/README.md`, and topic package READMEs.
