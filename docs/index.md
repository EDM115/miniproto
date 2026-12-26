---
title: Telegram MTProto for Python
description: Connect to Telegram from async Python. Build a bot or a user client, handle updates and transfer files with the miniproto library.
slug: /
template: splash
generated: false
editUrl: false
prev: false
next: false
hero:
  title: MTProto for Python.
  tagline: Build Telegram bots and user clients with async Python. Rust encrypts packets and moves file data off the event loop.
  actions:
    - text: Get started
      link: ./start/quickstart/
    - text: Build a bot
      link: ./tutorial/
      variant: secondary
---

Install with `uv add miniproto` or `python -m pip install miniproto`. You can use CPython 3.13 through 3.15 on Linux, macOS or Windows.

## Start with a working example

- [Five-minute quickstart](./start/quickstart.md) signs in a bot and checks its identity without sending a message.
- [Build a checklist bot](./tutorial/index.md) starts offline and finishes with a private Telegram bot that stores tasks in SQLite, handles inline buttons and exports a file.
- [Try the raw API](./start/raw-api.md) shows how to serialize a request offline and ask Telegram for its data center configuration.

## Build your client

- [Sign in a user](./start/authentication.md) by phone or QR code and keep the session encrypted between runs.
- [Receive updates](./guides/updates.md) with a callback or async iterator. Learn how the client recovers after a disconnect.
- [Transfer files](./guides/media.md) a chunk at a time, resume a download and set a memory budget.

## Find a method or type

Use the [Python reference](./reference/python/miniproto/index.md) for client methods and events, the [Telegram raw API](./reference/telegram/functions/index.md) for wire requests and the [Rust reference](./reference/rust/miniproto-native/index.md) for native routines. See [protocol coverage](./concepts/protocol-coverage.md) for compatibility and limits.

## Inside miniproto

Explore the [benchmark charts](./benchmarks.md) or read the [engineering blog](./blog/index.md) for explanations, experiments and design decisions.
