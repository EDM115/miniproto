---
title: "miniproto.config"
description: "Immutable configuration models for client connections, updates and media transfers."
generated: true
editUrl: false
language: "python"
kind: "module"
qualified_name: "miniproto.config"
source_path: "src/miniproto/config.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/config.py"
module: "miniproto.config"
---

## `miniproto.config`

Immutable configuration models for client connections, updates and media transfers.

## Types and constants

- [`TransportMode`](./transportmode/) — Public attribute `miniproto.config.TransportMode`.
- [`TransportProtocol`](./transportprotocol/) — Public attribute `miniproto.config.TransportProtocol`.
- [`UpdateQueueOverflowPolicy`](./updatequeueoverflowpolicy/) — Public attribute `miniproto.config.UpdateQueueOverflowPolicy`.

## Classes

- [`TransportConfig`](./transportconfig/) — Connection transport settings with validated timeouts and payload limits.
- [`DeviceInfo`](./deviceinfo/) — Application and device identity sent when initializing a Telegram session.
- [`ClientConfig`](./clientconfig/) — Immutable client configuration for authentication, session storage, RPCs, updates and media.
