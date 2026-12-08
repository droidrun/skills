# MCP skills

`shared/` holds the default skills. Each other folder is named for a key in the MCP server's `PROFILES` registry.

A skill under `<profile>/` is only for that MCP profile. Each plugin selects its MCP profile in its own configuration; the plugin name is not necessarily the profile name. If a profile skill folder name matches one in `shared/`, it replaces the entire shared skill for that profile. Plugins can also exclude shared skills in their own configuration. No profile-specific skills are defined yet.
