---
title: API Reference
description: Searchable Python, Rust and Telegram API documentation generated from the maintained source and pinned schemas.
slug: /reference/
generated: false
---

This reference covers the Python client, its native Rust extension and **Telegram layer 238**. Use the language and kind filters in search to narrow the results. A search for `messages.sendMessage()` finds the wire method, while `Client.send_message()` finds the Python helper. Read [protocol coverage](./concepts/protocol-coverage.md) for the limits of each workflow.

## Reference families

- [Python API](reference/python/miniproto/index.md) documents maintained modules, classes, methods, functions, attributes and type aliases from static Griffe analysis. Explicitly exported aliases point back to their canonical pages.
- [Rust API](reference/rust/miniproto-native/index.md) documents the maintained native crate from nightly rustdoc JSON and `cargo-docs-md`, including PyO3 binding names where applicable.
- [Telegram raw API](reference/telegram/index.md) documents generated functions, types, RPC errors, result families and constructor relationships from the pinned layer inputs without importing generated Python modules.

## Source and provenance

Every reference page links to its source. The [reference manifest](https://github.com/EDM115/miniproto/blob/master/docs/reference/manifest.json) lists generated routes and content hashes. To check the committed tree from a checkout, run `uv run poe docs --check`.
