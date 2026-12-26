# miniproto.event_loop.optimized_available()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/event_loop/optimized-available/

## `miniproto.event_loop.optimized_available()`

```python
optimized_available() -> bool
```

Return whether the platform's optimized event-loop backend can be loaded.

**Raises:**

- <code>Exception</code> – Propagates import failures other than an absent selected
backend package.
