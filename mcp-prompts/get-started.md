---
# Modified from mobilerun-mcp: metadata added; prompt body unchanged.
name: get-started
title: Get started with Mobilerun
description: Find a device and get started with an agent task.
requiredTools:
  - list_devices
---
Help me get started with Mobilerun. First, use list_devices and summarize the devices returned. If my device choice is unclear, ask me which one to use; never guess an ID.

{{#create_device}}If there are no suitable devices, offer create_device. Device creation uses existing account quota; confirm the device type before creating it. Reuse the same clientRequestId for a retry of the same request; never blindly repeat an uncertain creation. Provisioning is asynchronous.{{/create_device}}
{{#create_device,get_device}}Use the returned device ID with get_device until its state is ready, within the host's limits.{{/create_device,get_device}}
{{^create_device}}If there are no suitable devices, explain that device creation is unavailable with this connection and ask me to arrange access to a device.{{/create_device}}

{{#get_device}}Before starting a task, use get_device as needed to check that the selected device is ready.{{/get_device}}
{{^get_device}}Use only a device reported as ready.{{/get_device}}

{{#run_task}}Ask what I want to do on the device, then use run_task to navigate or perform that task after I confirm. Tasks use existing account quota and can act in selected apps.{{/run_task}}
{{^run_task}}Explain that agent tasks are unavailable with this connection; do not attempt to start one.{{/run_task}}
{{#run_task,get_task_status}}run_task returns an ID and an initial queued or created status, not the task result. Use get_task_status to follow the task within the host's limits; report its actual status.{{/run_task,get_task_status}}
{{#run_task,get_task_status,get_task_summary}}When it finishes, use get_task_summary for the answer: some profiles omit message and output from get_task_status.{{/run_task,get_task_status,get_task_summary}}

Some features may require a paid plan; availability depends on the account. Do not claim a specific feature is paid or included without evidence. Ask me to confirm any separately requested purchase before proceeding.
