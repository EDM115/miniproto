---
title: "miniproto.mtproto.codec.HttpWait"
description: "HTTP-only long-poll parameters, in milliseconds."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.mtproto.codec.HttpWait"
source_path: "src/miniproto/mtproto/codec.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/mtproto/codec.py#L462"
aliases: ["miniproto.mtproto.HttpWait"]
module: "miniproto.mtproto.codec"
---

## `miniproto.mtproto.codec.HttpWait`

```python
HttpWait(max_delay: int, wait_after: int, max_wait: int) -> None
```

HTTP-only long-poll parameters, in milliseconds.

**Attributes:**

- **max_delay** (<code>int</code>) – Maximum delay after the first queued message.
- **wait_after** (<code>int</code>) – Delay after the latest queued message.
- **max_wait** (<code>int</code>) – Maximum delay even when no messages arrive.
