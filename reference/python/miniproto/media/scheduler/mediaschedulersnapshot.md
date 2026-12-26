# miniproto.media.scheduler.MediaSchedulerSnapshot

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediaschedulersnapshot/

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
