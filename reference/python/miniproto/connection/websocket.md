# miniproto.connection.websocket

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/websocket/

## `miniproto.connection.websocket`

Binary WS/WSS byte streams beneath Telegram transport framing and obfuscation.

The connector owns TCP, proxy and TLS setup. WebSocket message boundaries are independent of MTProto packet boundaries, so neither direction reassembles or sizes an MTProto packet here.

## Functions

- [`upgrade_websocket()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/websocket/upgrade-websocket.md) — Upgrade an established TCP or TLS stream to Telegram's binary WebSocket transport
