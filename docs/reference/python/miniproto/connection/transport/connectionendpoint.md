---
title: "miniproto.connection.transport.ConnectionEndpoint"
description: "Validated TCP destination for an MTProto transport."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.connection.transport.ConnectionEndpoint"
source_path: "src/miniproto/connection/transport.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/transport.py#L55"
aliases: ["miniproto.connection.ConnectionEndpoint"]
module: "miniproto.connection.transport"
---

## `miniproto.connection.transport.ConnectionEndpoint`

```python
ConnectionEndpoint(host: str, port: int, dc_id: int | None = None, test_mode: bool = False, media_only: bool = False, this_port_only: bool = False, secret: bytes | None = None) -> None
```

Validated TCP destination for an MTProto transport.

**Parameters:**

- **host** (<code>str</code>) – DNS name or IP address to connect to; it must not be empty.
- **port** (<code>int</code>) – TCP port in the inclusive range 1 through 65535.
- **dc_id** (<code>int | None</code>) – Optional logical Telegram DC for MTProxy routing and TLS web host selection.
- **test_mode** (<code>bool</code>) – Whether to address Telegram's isolated test environment.
- **media_only** (<code>bool</code>) – Whether this is a dedicated media route rather than an ordinary or CDN endpoint.
- **this_port_only** (<code>bool</code>) – Whether Telegram prohibits connecting to this address on another port.
- **secret** (<code>bytes | None</code>) – Per-route transport key material for obfuscated-only endpoints, omitted from diagnostics.

**Raises:**

- <code>ValueError</code> – If either endpoint component is invalid.

## Public members

- [`from_dc()`](/reference/python/miniproto/connection/transport/connectionendpoint/from-dc/) — Carry the selected address, port and Telegram routing constraints through key exchange and reconnects
