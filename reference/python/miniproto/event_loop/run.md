# miniproto.event_loop.run()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/event_loop/run/

## `miniproto.event_loop.run()`

```python
run(main: Coroutine[Any, Any, T], *, debug: bool | None = None) -> T
```

Run one coroutine with an optimized `asyncio.Runner` when possible.

**Parameters:**

- **main** (<code>Coroutine[Any, Any, T]</code>) – The coroutine to execute until it returns or raises.
- **debug** (<code>bool | None</code>) – Passed to `asyncio.Runner`. `None` preserves asyncio's default. Explicit `True` selects the stdlib loop for the backend versions covered by the compatibility fallback.

**Returns:**

- <code>T</code> – The coroutine's result.

**Raises:**

- <code>BaseException</code> – Any exception raised by `main` or backend setup.

<details class="notes" open markdown="1">
<summary>Notes</summary>

The runner creates, closes and clears its loop. It must not be called
while another event loop is running in this thread.

</details>
