# miniproto.event_loop.backend()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/event_loop/backend/

## `miniproto.event_loop.backend()`

```python
backend() -> ModuleType | None
```

Load and return the optimized backend module when it is available.

**Returns:**

- <code>ModuleType | None</code> – The cached import of the platform-selected backend or `None` when
- <code>ModuleType | None</code> – that package is not installed.

**Raises:**

- <code>Exception</code> – Propagates an import failure raised inside the backend rather
than treating a broken installation as unavailable.
