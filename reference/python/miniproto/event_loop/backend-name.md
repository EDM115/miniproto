# miniproto.event_loop.backend_name()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/event_loop/backend-name/

## `miniproto.event_loop.backend_name()`

```python
backend_name() -> str
```

Return the optimized event-loop package selected for this platform.

**Returns:**

- <code>str</code> – `winloop` on Windows and `uvloop` on every other platform. The name
- <code>str</code> – is selected without importing or installing the package.
