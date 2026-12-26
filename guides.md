# Task-oriented guides

Source: https://edm115.github.io/miniproto/guides/

Use these guides to operate the current Alpha API. See the generated API reference for individual symbols and [development notes](https://edm115.github.io/miniproto/project/development.md) for local commands.

- [Choose an account and login flow](https://edm115.github.io/miniproto/start/authentication.md) for a bot, a phone challenge or QR approval.
- [Resolve a conversation](https://edm115.github.io/miniproto/guides/peers.md) with a username, message, typed peer or signed ID.
- [Updates and recovery](https://edm115.github.io/miniproto/guides/updates.md) explains queue limits, persistent cursors, difference recovery, handler ordering and cancellation.
- [Send and receive files](https://edm115.github.io/miniproto/guides/media.md) with streamed uploads, range downloads and a shared budget.
- [String-session migration](https://edm115.github.io/miniproto/guides/session-security.md#portable-session-strings) covers native, Telethon and Pyrogram session strings and the import safety checks.
- [Production operation](https://edm115.github.io/miniproto/guides/production-operation.md) covers ownership, shutdown, resources and redaction.
- [Observability](https://edm115.github.io/miniproto/guides/observability.md) covers logging, metrics and resource snapshots.
- [Transports, proxies and data centers](https://edm115.github.io/miniproto/guides/proxies-and-datacenters.md) compares TCP, WebSocket and HTTP and explains how primary and media connections move.
- [Event-loop ownership](https://edm115.github.io/miniproto/guides/event-loop-ownership.md) covers application-owned loops, runners and the legacy installer.
- [Troubleshooting](https://edm115.github.io/miniproto/guides/troubleshooting.md) gives targeted recovery paths for common startup, update, proxy, native and test-gate failures.
- [Native extension diagnosis](https://edm115.github.io/miniproto/guides/native-extension.md) explains the Rust extension probe and the Python fallback boundary.
- [Performance and benchmarks](https://edm115.github.io/miniproto/guides/performance-and-benchmarks.md) explains what the benchmark commands measure and which results are comparable.

New to MTProto? Start with [the checklist tutorial](https://edm115.github.io/miniproto/tutorial.md). For method signatures, use the [Python reference](https://edm115.github.io/miniproto/reference/python/miniproto.md).
