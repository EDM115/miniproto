# miniproto.connection.transport.StreamTransportBase.read_packet()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/streamtransportbase/read-packet/

## `miniproto.connection.transport.StreamTransportBase.read_packet()`

```python
read_packet(reader: asyncio.StreamReader) -> bytes
```

Read events until a payload arrives, raising decoded error frames.

**Parameters:**

- **reader** (<code>StreamReader</code>) – Sole-owner stream reader containing framed peer bytes.

<details class="notes" open markdown="1">
<summary>Notes</summary>

This inherits :meth:`read_event`'s single-reader ownership rule.

</details>
