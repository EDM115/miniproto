---
title: "miniproto.connection.transport.ConnectionEndpoint.from_dc"
description: "Carry the selected address, port and Telegram routing constraints through key exchange and reconnects"
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.connection.transport.ConnectionEndpoint.from_dc"
source_path: "src/miniproto/connection/transport.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/transport.py#L80"
aliases: ["miniproto.connection.ConnectionEndpoint.from_dc"]
module: "miniproto.connection.transport"
---

## `miniproto.connection.transport.ConnectionEndpoint.from_dc()`

```python
from_dc(option: DCOption, *, test_mode: bool) -> ConnectionEndpoint
```

Carry the selected address, port and Telegram routing constraints through key exchange and reconnects

**Parameters:**

- **option** (<code>[DCOption](/reference/python/miniproto/session/models/dcoption/)</code>) – Selected MTProto datacenter route.
- **test_mode** (<code>bool</code>) – Whether to use Telegram test servers.
