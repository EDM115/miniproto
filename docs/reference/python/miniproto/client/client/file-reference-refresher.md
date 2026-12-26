---
title: "miniproto.client.Client.file_reference_refresher"
description: "Create a one-use lookup for a specific file source that the automatic cache omits."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.client.Client.file_reference_refresher"
source_path: "src/miniproto/client.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/client.py#L2113"
aliases: ["miniproto.Client.file_reference_refresher"]
module: "miniproto.client"
---

## `miniproto.client.Client.file_reference_refresher()`

```python
file_reference_refresher(source: FileReferenceSource) -> AsyncFileReferenceRefresher
```

Create a one-use lookup for a specific file source that the automatic cache omits.

Pass the callback as `file_reference_refresher` to `download_media` or `iter_download` on this client. Creating the callback makes no request. A rejected reference can trigger a targeted Telegram read, without purchasing media, fetching a URL directly or adding the source to the automatic cache. Discard unused callbacks when the operation ends.

**Parameters:**

- **source** (<code>[FileReferenceSource](/reference/python/miniproto/media/references/filereferencesource/)</code>) – An observed WebPage, a message with already revealed paid media, or a request for a single admin-log event or Stars transaction belonging to this login.

**Returns:**

- <code>[AsyncFileReferenceRefresher](/reference/python/miniproto/media/references/asyncfilereferencerefresher/)</code> – Async callback bound to the client's current login, for a single download.
