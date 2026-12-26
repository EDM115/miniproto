---
title: "miniproto.connection.obfuscation.ObfuscatedStream"
description: "Hold only the independent transforms and public preamble for one connection."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.connection.obfuscation.ObfuscatedStream"
source_path: "src/miniproto/connection/obfuscation.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/obfuscation.py#L98"
module: "miniproto.connection.obfuscation"
---

## `miniproto.connection.obfuscation.ObfuscatedStream`

```python
ObfuscatedStream(endpoint: ConnectionEndpoint, config: TransportConfig, tag: bytes) -> None
```

Hold only the independent transforms and public preamble for one connection.

Initialize stream state once per connection, never reusing counters across reconnects

**Parameters:**

- **endpoint** (<code>[ConnectionEndpoint](/reference/python/miniproto/connection/transport/connectionendpoint/)</code>) – Telegram datacenter and optional per-route obfuscation secret.
- **config** (<code>[TransportConfig](/reference/python/miniproto/config/transportconfig/)</code>) – Transport settings, possibly containing the MTProxy URL.
- **tag** (<code>bytes</code>) – Abridged, intermediate or padded intermediate framing identifier.
