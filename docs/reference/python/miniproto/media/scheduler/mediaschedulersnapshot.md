---
title: "miniproto.media.scheduler.MediaSchedulerSnapshot"
description: "Snapshot of byte usage and transfer counts for one DC/direction scheduler."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.media.scheduler.MediaSchedulerSnapshot"
source_path: "src/miniproto/media/scheduler.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/media/scheduler.py#L26"
module: "miniproto.media.scheduler"
---

## `miniproto.media.scheduler.MediaSchedulerSnapshot`

```python
MediaSchedulerSnapshot(max_bytes: int, active_bytes: int, queued_bytes: int, active_transfers: int, queued_transfers: int, grants: int, grants_by_transfer: dict[str, int]) -> None
```

Snapshot of byte usage and transfer counts for one DC/direction scheduler.

**Attributes:**

- **max_bytes** (<code>int</code>) – Per-data-centre and direction byte ceiling in bytes.
- **active_bytes** (<code>int</code>) – Charged bytes reserved by unreleased permits.
- **queued_bytes** (<code>int</code>) – Charged bytes waiting for a permit.
- **active_transfers** (<code>int</code>) – Transfers with at least one live permit.
- **queued_transfers** (<code>int</code>) – Transfers with at least one queued acquire.
- **grants** (<code>int</code>) – Total permits granted by this scheduler since creation.
- **grants_by_transfer** (<code>dict[str, int]</code>) – Grant counts for currently registered or draining transfers, keyed by transfer identifier.
