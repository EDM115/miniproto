# miniproto.event_loop.backend_version()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/event_loop/backend-version/

## `miniproto.event_loop.backend_version()`

```python
backend_version() -> str | None
```

Return the installed optimized backend version, if available.

**Returns:**

- <code>str | None</code> – Distribution metadata, then the backend's `__version__` fallback, or
- <code>str | None</code> – `None` when no backend is importable or exposes a version.

**Raises:**

- <code>Exception</code> – Propagates failures while importing the selected backend.
