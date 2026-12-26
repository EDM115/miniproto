# miniproto.session.storage.InMemorySessionStorage.save()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/inmemorysessionstorage/save/

## `miniproto.session.storage.InMemorySessionStorage.save()`

```python
save(data: SessionPayload) -> None
```

Atomically replace state and advance only changed domain revisions.

**Parameters:**

- **data** (<code>SessionPayload</code>) – Session mapping or typed record to deep-copy and persist.
