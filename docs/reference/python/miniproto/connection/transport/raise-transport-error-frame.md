---
title: "miniproto.connection.transport.raise_transport_error_frame"
description: "Raise the domain exception corresponding to a negative transport code."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.connection.transport.raise_transport_error_frame"
source_path: "src/miniproto/connection/transport.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/transport.py#L966"
module: "miniproto.connection.transport"
---

## `miniproto.connection.transport.raise_transport_error_frame()`

```python
raise_transport_error_frame(code: int) -> None
```

Raise the domain exception corresponding to a negative transport code.

Code 429 becomes :class:`~miniproto.errors.TransportFlood`. Other codes become :class:`TransportError` with the absolute protocol value in `code`.

**Parameters:**

- **code** (<code>int</code>) – Signed integer carried by a decoded transport error frame.
