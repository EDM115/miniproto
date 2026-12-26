# miniproto.event_loop.new_event_loop()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/event_loop/new-event-loop/

## `miniproto.event_loop.new_event_loop()`

```python
new_event_loop() -> asyncio.AbstractEventLoop
```

Create and register an optimized loop, falling back to asyncio's loop.

**Returns:**

- <code>AbstractEventLoop</code> – A newly created event loop, also made current with
- <code>AbstractEventLoop</code> – func:`asyncio.set_event_loop` for the calling thread.

**Raises:**

- <code>Exception</code> – Propagates a selected backend import failure other than a
missing package.

<details class="notes" open markdown="1">
<summary>Notes</summary>

Callers own the returned loop's lifecycle. Use it as an
`asyncio.Runner` factory or close it after standalone use.

</details>
