---
name: routines
description: Use when a user wants to schedule recurring or triggered work with routines, or inspect, pause or troubleshoot an existing routine.
---

# Routines

Routines are flows; their runs are executions. For a one-off phone goal, use `mobile-tasks` instead.

## Create or edit

Direct the user to [Cloud Routines](https://cloud.mobilerun.ai/routines) to build and test the routine. Do not assemble a routine from `create_action`, `create_trigger`, `manage_flow_clone` or other MCP tools.

App, device and platform event triggers are Soon. Offer a schedule or API-triggered alternative.

## Inspect and control

Use host tool discovery first. Use these tools only when exposed by the current connection, and check their arguments:

- List and inspect routines with `list_workflow_resources_flow` and `get_workflow_resource_flow`.
- List and inspect runs with `list_workflow_resources_execution` and `get_workflow_resource_execution`; use `manage_flow_execution_metrics` for aggregate execution statistics.
- Pause with `manage_flow_update` and `enabled: false`; resume with the same tool and `enabled: true`. Do so only when the user asks and the required tool and arguments are exposed. Resuming does not run the routine itself, but future triggers may start paid automation.

If a tool is unavailable, direct the user to Cloud Routines. Do not switch profiles, endpoints or credentials to bypass restrictions.
