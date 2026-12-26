---
title: "miniproto.media.references"
description: "Login-local sources for renewing Telegram document and photo references."
generated: true
editUrl: false
language: "python"
kind: "module"
qualified_name: "miniproto.media.references"
source_path: "src/miniproto/media/references.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/media/references.py"
module: "miniproto.media.references"
---

## `miniproto.media.references`

Login-local sources for renewing Telegram document and photo references.

Only known media-bearing paths are inspected. The cache keeps bounded source descriptors and reference bytes, never complete messages, user records or session credentials.

## Types and constants

- [`AsyncFileReferenceRefresher`](./asyncfilereferencerefresher/) — Public type alias `miniproto.media.references.AsyncFileReferenceRefresher`.
- [`FileReferenceSource`](./filereferencesource/) — Public type alias `miniproto.media.references.FileReferenceSource`.

## Classes

- [`FileReferenceCache`](./filereferencecache/) — Remember a bounded set of file origins within a single client login.
