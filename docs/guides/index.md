---
title: Task-oriented guides
description: Operational guidance for updates, sessions, event loops, observability, networking, native support and benchmarks.
slug: /guides
generated: false
---

Use these guides to operate the current Alpha API. See the generated API reference for individual symbols and [development notes](../project/development.md) for local commands.

- [Choose an account and login flow](../start/authentication.md) for a bot, a phone challenge or QR approval.
- [Resolve a conversation](./peers.md) with a username, message, typed peer or signed ID.
- [Updates and recovery](./updates.md) explains queue limits, persistent cursors, difference recovery, handler ordering and cancellation.
- [Send and receive files](./media.md) with streamed uploads, range downloads and a shared budget.
- [String-session migration](./session-security.md#portable-session-strings) covers native, Telethon and Pyrogram session strings and the import safety checks.
- [Production operation](./production-operation.md) covers ownership, shutdown, resources and redaction.
- [Observability](./observability.md) covers logging, metrics and resource snapshots.
- [Transports, proxies and data centers](./proxies-and-datacenters.md) compares TCP, WebSocket and HTTP and explains how primary and media connections move.
- [Event-loop ownership](./event-loop-ownership.md) covers application-owned loops, runners and the legacy installer.
- [Troubleshooting](./troubleshooting.md) gives targeted recovery paths for common startup, update, proxy, native and test-gate failures.
- [Native extension diagnosis](./native-extension.md) explains the Rust extension probe and the Python fallback boundary.
- [Performance and benchmarks](./performance-and-benchmarks.md) explains what the benchmark commands measure and which results are comparable.

New to MTProto? Start with [the checklist tutorial](../tutorial/index.md). For method signatures, use the [Python reference](../reference/python/miniproto/index.md).
