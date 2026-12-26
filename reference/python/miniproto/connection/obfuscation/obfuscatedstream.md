# miniproto.connection.obfuscation.ObfuscatedStream

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/obfuscation/obfuscatedstream/

## `miniproto.connection.obfuscation.ObfuscatedStream`

```python
ObfuscatedStream(endpoint: ConnectionEndpoint, config: TransportConfig, tag: bytes) -> None
```

Hold only the independent transforms and public preamble for one connection.

Initialize stream state once per connection, never reusing counters across reconnects

**Parameters:**

- **endpoint** (<code>[ConnectionEndpoint](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/connectionendpoint.md)</code>) – Telegram datacenter and optional per-route obfuscation secret.
- **config** (<code>[TransportConfig](https://edm115.github.io/miniproto/reference/python/miniproto/config/transportconfig.md)</code>) – Transport settings, possibly containing the MTProxy URL.
- **tag** (<code>bytes</code>) – Abridged, intermediate or padded intermediate framing identifier.
