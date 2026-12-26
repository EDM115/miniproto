---
title: "miniproto.invoke.result_type_for_request"
description: "Return the innermost request's declared TL ``RESULT_TYPE``, when available."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.invoke.result_type_for_request"
source_path: "src/miniproto/invoke.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/invoke.py#L340"
module: "miniproto.invoke"
---

## `miniproto.invoke.result_type_for_request()`

```python
result_type_for_request(raw_request: object) -> str | None
```

Return the innermost request's declared TL `RESULT_TYPE`, when available.

**Parameters:**

- **raw_request** (<code>object</code>) – Constructor-backed Telegram request whose class may declare a result type.
