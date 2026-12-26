# miniproto.connection.transport.ConnectionEndpoint.from_dc()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/connectionendpoint/from-dc/

## `miniproto.connection.transport.ConnectionEndpoint.from_dc()`

```python
from_dc(option: DCOption, *, test_mode: bool) -> ConnectionEndpoint
```

Carry the selected address, port and Telegram routing constraints through key exchange and reconnects

**Parameters:**

- **option** (<code>[DCOption](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/dcoption.md)</code>) – Selected MTProto datacenter route.
- **test_mode** (<code>bool</code>) – Whether to use Telegram test servers.
