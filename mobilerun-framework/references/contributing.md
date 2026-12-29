# Contributing and migration

Read the framework's `AGENTS.md` and the target package README before changing code. Native device behavior and resource collections belong in `mobilerun-core`. Operators, recording, screens and account workflows belong in the framework. Features own their CLI and must not be imported by shared packages. Use public core APIs and fakes in unit tests. Paid smoke tests and cloud operations require approval.

For code written for 1.x, follow the [Upgrading to 2.0 table](https://github.com/droidrun/mobilerun/blob/master/CHANGELOG.md#upgrading-to-20).

For CLI device commands use decorators from `mobilerun.cli.devices.base.device` to receive Core device handles. CLI commands own their confirmations. Update package documentation, run offline unit tests and the repo's lint, format and type checks. Avoid logging secrets.
