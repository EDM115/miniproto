# miniproto.updates.state.UpdateCursor.with_entities()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/updates/state/updatecursor/with-entities/

## `miniproto.updates.state.UpdateCursor.with_entities()`

```python
with_entities(entities: Iterable[EntityReference]) -> UpdateCursor
```

Return a cursor with incoming entities merged by peer kind and identifier.

**Parameters:**

- **entities** (<code>Iterable[[EntityReference](https://edm115.github.io/miniproto/reference/python/miniproto/updates/state/entityreference.md)]</code>) – Entity references observed in newly processed update data.
