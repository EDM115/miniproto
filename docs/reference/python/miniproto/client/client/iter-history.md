---
title: "miniproto.client.Client.iter_history"
description: "Yield concrete messages from newest to oldest, fetching a page only when the caller needs it."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.client.Client.iter_history"
source_path: "src/miniproto/client.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/client.py#L1172"
aliases: ["miniproto.Client.iter_history"]
module: "miniproto.client"
---

## `miniproto.client.Client.iter_history()`

```python
iter_history(peer: Peer | str | int, *, limit: int | None = None, offset_id: int = 0, offset_date: int = 0, max_id: int = 0, min_id: int = 0, page_size: int = 100, request_timeout: float | None = None, flood_sleep_threshold: int | None = None, retry: bool | None = None) -> AsyncGenerator[Message]
```

Yield concrete messages from newest to oldest, fetching a page only when the caller needs it.

**Parameters:**

- **peer** (<code>[Peer](/reference/python/miniproto/types/peer/) | str | int</code>) – Conversation to read using a user account.
- **limit** (<code>int | None</code>) – Maximum messages to yield. Omit for all available history, or pass zero to make no requests.
- **offset_id** (<code>int</code>) – Start before this message ID. Zero starts at the latest message.
- **offset_date** (<code>int</code>) – Optional Unix time for the first page.
- **max_id** (<code>int</code>) – Exclude this ID and newer messages.
- **min_id** (<code>int</code>) – Exclude this ID and older messages.
- **page_size** (<code>int</code>) – Maximum messages to fetch at once, from 1 to 100.
- **request_timeout** (<code>float | None</code>) – Optional timeout in seconds for each request.
- **flood_sleep_threshold** (<code>int | None</code>) – Highest server wait the client may sleep through.
- **retry** (<code>bool | None</code>) – Optional retry override for each history request.

Empty messages and service entries advance the pagination cursor without consuming the caller's limit. An overlapping page cannot emit an earlier message twice.
