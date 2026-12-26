---
title: "miniproto.connection.http.HttpTransport.send"
description: "Write a POST and leave its response to the session receiver"
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.connection.http.HttpTransport.send"
source_path: "src/miniproto/connection/http.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/http.py#L291"
module: "miniproto.connection.http"
---

## `miniproto.connection.http.HttpTransport.send()`

```python
send(payload: bytes, *, quick_ack: bool = False) -> None
```

Write a POST and leave its response to the session receiver

**Parameters:**

- **payload** (<code>bytes</code>) – One bounded unframed MTProto packet.
- **quick_ack** (<code>bool</code>) – Must be false because HTTP has no MTProto quick-ACK framing.
