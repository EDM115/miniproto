---
title: "miniproto.connection.http.HttpTransport.send_http_wait"
description: "Block on a dedicated long poll and deliver its response or failure through recv"
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.connection.http.HttpTransport.send_http_wait"
source_path: "src/miniproto/connection/http.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/http.py#L304"
module: "miniproto.connection.http"
---

## `miniproto.connection.http.HttpTransport.send_http_wait()`

```python
send_http_wait(payload: bytes) -> None
```

Block on a dedicated long poll and deliver its response or failure through recv

**Parameters:**

- **payload** (<code>bytes</code>) – An encrypted envelope containing the sender's http_wait query.
