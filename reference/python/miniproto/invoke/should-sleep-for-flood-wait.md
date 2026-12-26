# miniproto.invoke.should_sleep_for_flood_wait()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/invoke/should-sleep-for-flood-wait/

## `miniproto.invoke.should_sleep_for_flood_wait()`

```python
should_sleep_for_flood_wait(error: FloodWait, threshold: int | None) -> bool
```

Return whether a flood wait is short enough for automatic sleeping.

A `None` threshold disables automatic waiting; otherwise the wait must not
exceed the configured threshold in seconds.

**Parameters:**

- **error** (<code>[FloodWait](https://edm115.github.io/miniproto/reference/python/miniproto/errors/floodwait.md)</code>) – Classified Telegram flood-wait response.
- **threshold** (<code>int | None</code>) – Maximum automatically slept duration in seconds or `None` to disable it.
