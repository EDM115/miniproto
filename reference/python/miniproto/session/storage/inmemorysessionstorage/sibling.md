# miniproto.session.storage.InMemorySessionStorage.sibling()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/inmemorysessionstorage/sibling/

## `miniproto.session.storage.InMemorySessionStorage.sibling()`

```python
sibling(name: str) -> InMemorySessionStorage
```

Return a stable independent named in-memory sibling storage.

**Raises:**

- <code>ValueError</code> – If the portable sibling name contains unsafe characters.

**Parameters:**

- **name** (<code>str</code>) – Portable sibling identifier used as the stable lookup key.
