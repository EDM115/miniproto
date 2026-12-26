# miniproto.event_loop.install_error()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/event_loop/install-error/

## `miniproto.event_loop.install_error()`

```python
install_error() -> Exception | None
```

Return the most recent explicit-install or backend-load error, if any.

**Returns:**

- <code>Exception | None</code> – The stored exception from :func:`install` or backend import, otherwise
- <code>Exception | None</code> – `None`. Reading this value never retries installation.
