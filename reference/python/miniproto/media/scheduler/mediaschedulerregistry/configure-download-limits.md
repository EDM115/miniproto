# miniproto.media.scheduler.MediaSchedulerRegistry.configure_download_limits()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediaschedulerregistry/configure-download-limits/

## `miniproto.media.scheduler.MediaSchedulerRegistry.configure_download_limits()`

```python
configure_download_limits(*, small_limit: int, large_limit: int) -> None
```

Update limits for future and existing download schedulers.

**Parameters:**

- **small_limit** (<code>int</code>) – Positive concurrent small-download transfer cap.
- **large_limit** (<code>int</code>) – Positive concurrent large-download transfer cap.

**Raises:**

- <code>ValueError</code> – If either concurrent-transfer limit is not positive.
