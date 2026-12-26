---
title: "miniproto.file_id.encode_file_id"
description: "Encode supported Telegram media or input locations into a local file ID."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.file_id.encode_file_id"
source_path: "src/miniproto/file_id.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/file_id.py#L146"
aliases: ["miniproto.encode_file_id"]
module: "miniproto.file_id"
---

## `miniproto.file_id.encode_file_id()`

```python
encode_file_id(media: Media | object) -> str
```

Encode supported Telegram media or input locations into a local file ID.

Encoding validates integer ranges and size limits shared with decoding. Encoding makes no Telegram request and does not renew file references.

**Parameters:**

- **media** (<code>[Media](/reference/python/miniproto/types/media/) | object</code>) – A `Media` value, supported generated media object or input file location.

**Returns:**

- <code>str</code> – Canonical URL-safe `mpf1_` identifier containing the reusable location fields.

**Raises:**

- <code>TypeError</code> – If the location shape is unsupported or an extracted field is not JSON-serializable.
- <code>ValueError</code> – The source is protected or self-destructing, it has no downloadable photo variant or an extracted field violates a size or encoding constraint.
