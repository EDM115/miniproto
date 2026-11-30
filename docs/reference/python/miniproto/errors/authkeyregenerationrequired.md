---
title: "miniproto.errors.AuthKeyRegenerationRequired"
description: "Authentication key is duplicated or unsynchronized and must be replaced."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.errors.AuthKeyRegenerationRequired"
source_path: "src/miniproto/errors.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/errors.py#L449"
aliases: ["miniproto.AuthKeyRegenerationRequired"]
module: "miniproto.errors"
---

## `miniproto.errors.AuthKeyRegenerationRequired`

```python
AuthKeyRegenerationRequired(message: str = 'auth key must be regenerated', *, request: object | None = None, context: Mapping[str, Any] | None = None) -> None
```

Bases: <code>[AuthError](/reference/python/miniproto/errors/autherror/)</code>

Authentication key is duplicated or unsynchronized and must be replaced.

Create an auth-key-regeneration failure with status code 406.

**Parameters:**

- **message** (<code>str</code>) – Telegram key-regeneration requirement text.
- **request** (<code>object | None</code>) – Optional request attempted with the unsynchronized key.
- **context** (<code>Mapping[str, Any] | None</code>) – Optional secret-safe diagnostic metadata.
