# Build a CLI plugin

Install a Python package with this entry point:

```toml
[project.entry-points."mobilerun.cli"]
hello = "example_plugin.cli:hello"
```

```python
# example_plugin/cli.py
import click

PLUGIN_API_VERSION = 1

@click.command()
def hello():
    click.echo("Hello from a plugin")
```

`mobilerun hello` prints the greeting. Discovery reads distribution metadata;
the framework imports the entry module when the command is invoked, then checks
its runtime `PLUGIN_API_VERSION` attribute against the framework's version. Import-time
code runs before the check. The export must be a Click command or group.

`mobilerun plugins list` does not import plugin code. `mobilerun plugins list
--check` loads unshadowed entries, so use it only with trusted plugins.
Built-in command names take precedence. Install the plugin in the same Python
environment as Mobilerun.
