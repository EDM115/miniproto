---
title: "miniproto.types.NewMessage"
description: "Update emitted for a newly received message."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.types.NewMessage"
source_path: "src/miniproto/types.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/types.py#L141"
aliases: ["miniproto.NewMessage"]
module: "miniproto.types"
---

## `miniproto.types.NewMessage`

```python
NewMessage(date: datetime = _utc_now(), raw: object | None = None, message: Message | None = None, metadata: dict[str, Any] = dict()) -> None
```

Bases: <code>[Update](/reference/python/miniproto/types/update/)</code>

Update emitted for a newly received message.

**Attributes:**

- **date** (<code>datetime</code>) – Inherited update timestamp, generated as current UTC time when omitted.
- **raw** (<code>object | None</code>) – Inherited optional original Telegram TL object.
- **message** (<code>[Message](/reference/python/miniproto/types/message/) | None</code>) – Converted message when supported, with raw TL media retained for pushed updates. Use `media_from_raw` from `miniproto.media` to obtain a normalized `Media` and its `file_id`.
- **metadata** (<code>dict[str, Any]</code>) – Additional update-specific values.
