# miniproto.updates.state.UpdateCursor.with_channel_state()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/updates/state/updatecursor/with-channel-state/

## `miniproto.updates.state.UpdateCursor.with_channel_state()`

```python
with_channel_state(channel_id: int, *, pts: int, date: datetime | int | float | str | None = None) -> UpdateCursor
```

Return a cursor with one channel's PTS state replaced or added.

**Parameters:**

- **channel_id** (<code>int</code>) – Telegram channel identifier whose cursor is updated.
- **pts** (<code>int</code>) – Replacement channel persistent timestamp.
- **date** (<code>datetime | int | float | str | None</code>) – Optional channel datetime/string/Unix timestamp; aware values retain their timezone.
