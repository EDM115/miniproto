---
title: "miniproto.connection.websocket"
description: "Binary WS/WSS byte streams beneath Telegram transport framing and obfuscation."
generated: true
editUrl: false
language: "python"
kind: "module"
qualified_name: "miniproto.connection.websocket"
source_path: "src/miniproto/connection/websocket.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/websocket.py"
module: "miniproto.connection.websocket"
---

## `miniproto.connection.websocket`

Binary WS/WSS byte streams beneath Telegram transport framing and obfuscation.

The connector owns TCP, proxy and TLS setup. WebSocket message boundaries are independent of MTProto packet boundaries, so neither direction reassembles or sizes an MTProto packet here.

## Functions

- [`upgrade_websocket()`](./upgrade-websocket/) — Upgrade an established TCP or TLS stream to Telegram's binary WebSocket transport
