# miniproto.updates.state.UpdateCursor.with_initial_channels()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/updates/state/updatecursor/with-initial-channels/

## `miniproto.updates.state.UpdateCursor.with_initial_channels()`

```python
with_initial_channels(states: Mapping[int, int]) -> UpdateCursor
```

Seed all missing channel cursors from one server snapshot in a single pass.

**Parameters:**

- **states** (<code>Mapping[int, int]</code>) – Channel identifiers mapped to the reported PTS values.
