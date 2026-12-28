# Telegram MTProto for Python

Source: https://edm115.github.io/miniproto/

Connect to Telegram from async Python. Build a bot or a user client, handle updates and transfer files with the miniproto library.

Install with `uv add miniproto` or `python -m pip install miniproto`. You can use CPython 3.13 through 3.15 on Linux, macOS or Windows.

## Start with a working example

- [Five-minute quickstart](https://edm115.github.io/miniproto/start/quickstart.md) signs in a bot and checks its identity without sending a message.
- [Build a checklist bot](https://edm115.github.io/miniproto/tutorial.md) starts offline and finishes with a private Telegram bot that stores tasks in SQLite, handles inline buttons and exports a file.
- [Try the raw API](https://edm115.github.io/miniproto/start/raw-api.md) shows how to serialize a request offline and ask Telegram for its data center configuration.

## Build your client

- [Sign in a user](https://edm115.github.io/miniproto/start/authentication.md) by phone or QR code and keep the session encrypted between runs.
- [Receive updates](https://edm115.github.io/miniproto/guides/updates.md) with a callback or async iterator. Learn how the client recovers after a disconnect.
- [Transfer files](https://edm115.github.io/miniproto/guides/media.md) a chunk at a time, resume a download and set a memory budget.

## Find a method or type

Use the [Python reference](https://edm115.github.io/miniproto/reference/python/miniproto.md) for client methods and events, the [Telegram raw API](https://edm115.github.io/miniproto/reference/telegram/functions.md) for wire requests and the [Rust reference](https://edm115.github.io/miniproto/reference/rust/miniproto-native.md) for native routines. See [protocol coverage](https://edm115.github.io/miniproto/concepts/protocol-coverage.md) for compatibility and limits.

## Inside miniproto

Explore the [benchmark charts](https://edm115.github.io/miniproto/benchmarks.md) or read the [engineering blog](https://edm115.github.io/miniproto/blog.md) for explanations, experiments and design decisions.
