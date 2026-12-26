# miniproto.session.storage.SessionStorage.domain_revisions()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/sessionstorage/domain-revisions/

## `miniproto.session.storage.SessionStorage.domain_revisions()`

```python
domain_revisions() -> Mapping[str, int]
```

Return detached, instance-local change counters per logical domain.

Counters increase after logical changes through this instance. They are neither persisted nor a signal of writes through other storage instances.
