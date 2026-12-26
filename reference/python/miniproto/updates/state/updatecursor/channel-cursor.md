# miniproto.updates.state.UpdateCursor.channel_cursor()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/updates/state/updatecursor/channel-cursor/

## `miniproto.updates.state.UpdateCursor.channel_cursor()`

```python
channel_cursor(channel_id: int) -> ChannelUpdateCursor
```

Return the channel cursor or a zero-PTS cursor when this channel is not known.

**Parameters:**

- **channel_id** (<code>int</code>) – Telegram channel identifier to look up.
