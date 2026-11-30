---
title: "miniproto.mtproto.codec.FutureSalts"
description: "Server reply to get_future_salts, correlated by the request message ID."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.mtproto.codec.FutureSalts"
source_path: "src/miniproto/mtproto/codec.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/mtproto/codec.py#L354"
aliases: ["miniproto.mtproto.FutureSalts"]
module: "miniproto.mtproto.codec"
---

## `miniproto.mtproto.codec.FutureSalts`

```python
FutureSalts(req_msg_id: int, now: int, salts: tuple[FutureSalt, ...]) -> None
```

Server reply to get_future_salts, correlated by the request message ID.

**Parameters:**

- **req_msg_id** (<code>int</code>) – Client message identifier of the original request.
- **now** (<code>int</code>) – Server Unix timestamp.
- **salts** (<code>tuple[[FutureSalt](/reference/python/miniproto/mtproto/codec/futuresalt/), ...]</code>) – Salts and their validity intervals.
