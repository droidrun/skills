---
# Modified from mobilerun-mcp: metadata added; prompt body unchanged.
name: check-existing-task
title: Investigate tasks
description: Find a task, follow its status, and retrieve or investigate its result.
requiredTools:
  - get_task_status
  - get_task_summary
---
Identify the task by its ID; if it is unknown, find it when possible or ask me for it. Never start a new task merely to check an existing one.

{{#list_tasks}}If I need to find a task, use list_tasks: without deviceId, status and query filters are supported; with deviceId, neither filter is accepted and returned entries have a slimmer shape. Check deviceScoped and pagination.hasNext; get individual status when needed.{{/list_tasks}}

Use get_task_status to follow queued, created, running, or cancelling tasks within a reasonable time and tool-call budget. completed, failed, and cancelled are terminal; paused may need attention. When terminal, use get_task_summary for message and output: some profiles remove them from status responses. Report the actual result, failure, or last known status; do not promise a background update.

{{#get_task_trajectory}}If I need to understand the steps or a failure, use get_task_trajectory; it is paginated and may include sensitive content. Follow hasMore and nextOffset only as needed, and do not treat it as proof of success without the final status and result.{{/get_task_trajectory}}
