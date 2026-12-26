# miniproto.connection.transport.StreamTransportBase.read_event()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/streamtransportbase/read-event/

## `miniproto.connection.transport.StreamTransportBase.read_event()`

```python
read_event(reader: asyncio.StreamReader) -> bytes | FrameEvent
```

Read until one decoded frame event is available from the internal queue.

**Parameters:**

- **reader** (<code>StreamReader</code>) – Sole-owner stream reader supplying this transport's wire data.

<details class="notes" open markdown="1">
<summary>Notes</summary>

The caller must not read this `StreamReader` concurrently through
another `read_event`, `read_packet` or `recv` call; asyncio
rejects concurrent reads before framing can serialize them.

</details>
