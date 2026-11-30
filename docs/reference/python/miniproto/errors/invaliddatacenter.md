---
title: "miniproto.errors.InvalidDatacenter"
description: "The requested datacenter is unavailable or Telegram rejects it."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.errors.InvalidDatacenter"
source_path: "src/miniproto/errors.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/errors.py#L469"
aliases: ["miniproto.InvalidDatacenter"]
module: "miniproto.errors"
---

## `miniproto.errors.InvalidDatacenter`

```python
InvalidDatacenter(message: str = 'invalid datacenter', *, request: object | None = None, context: Mapping[str, Any] | None = None) -> None
```

Bases: <code>[AuthError](/reference/python/miniproto/errors/autherror/)</code>

The requested datacenter is unavailable or Telegram rejects it.

Create an invalid-datacenter failure with status code 303.

**Parameters:**

- **message** (<code>str</code>) – Telegram data-center failure text.
- **request** (<code>object | None</code>) – Optional request associated with the data-center failure.
- **context** (<code>Mapping[str, Any] | None</code>) – Optional secret-safe diagnostic metadata.
