---
title: "miniproto.config.TransportConfig"
description: "Connection transport settings with validated timeouts and payload limits."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.config.TransportConfig"
source_path: "src/miniproto/config.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/config.py#L51"
aliases: ["miniproto.TransportConfig"]
module: "miniproto.config"
---

## `miniproto.config.TransportConfig`

```python
TransportConfig(mode: TransportMode = 'tcp_abridged', connect_timeout: float = 10.0, read_timeout: float = 30.0, write_timeout: float = 30.0, reconnect_backoff_initial: float = 0.25, reconnect_backoff_max: float = 5.0, max_payload_size: int = 16 * 1024 * 1024, proxy: str | None = None, protocol: TransportProtocol = 'tcp', obfuscated: bool = False, compress_requests: bool = True) -> None
```

Connection transport settings with validated timeouts and payload limits.

**Attributes:**

- **mode** (<code>[TransportMode](/reference/python/miniproto/config/transportmode/)</code>) – TCP framing mode, defaulting to `"tcp_abridged"`.
- **connect_timeout** (<code>float</code>) – Maximum seconds allowed to establish a connection.
- **read_timeout** (<code>float</code>) – Maximum seconds allowed for a transport read.
- **write_timeout** (<code>float</code>) – Maximum seconds allowed for a transport write.
- **reconnect_backoff_initial** (<code>float</code>) – Initial reconnect delay in seconds.
- **reconnect_backoff_max** (<code>float</code>) – Maximum reconnect delay in seconds.
- **max_payload_size** (<code>int</code>) – Transport payload limit in bytes, also used to bound decompression of RPC results and pushed updates.
- **proxy** (<code>str | None</code>) – Optional SOCKS5, HTTP(S) CONNECT or MTProxy URL, hidden from representations.
- **protocol** (<code>[TransportProtocol](/reference/python/miniproto/config/transportprotocol/)</code>) – Telegram transport, defaulting to TCP. HTTP(S) and WS(S) require the `web` extra. HTTP(S) uses HTTP message boundaries and ignores `mode`.
- **obfuscated** (<code>bool</code>) – Use Telegram transport obfuscation over TCP. WebSocket connections and MTProxy always use it. It adds no authentication and does not replace MTProto encryption.
- **compress_requests** (<code>bool</code>) – Apply gzip to eligible text and batched API queries when the complete wire representation saves at least ten percent. Binary upload parts and authentication methods are excluded.
