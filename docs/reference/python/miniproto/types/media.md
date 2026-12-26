---
title: "miniproto.types.Media"
description: "Normalized Telegram media descriptor used for upload and download helpers."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.types.Media"
source_path: "src/miniproto/types.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/types.py#L71"
aliases: ["miniproto.Media"]
module: "miniproto.types"
---

## `miniproto.types.Media`

```python
Media(id: int, mime_type: str | None = None, size: int | None = None, file_name: str | None = None, raw: object | None = None, access_hash: int | None = None, file_reference: bytes | None = None, dc_id: int | None = None, location: object | None = None, protected: bool = False) -> None
```

Normalized Telegram media descriptor used for upload and download helpers.

**Attributes:**

- **id** (<code>int</code>) – Telegram media identifier.
- **mime_type** (<code>str | None</code>) – Optional declared content type.
- **size** (<code>int | None</code>) – Optional byte size.
- **file_name** (<code>str | None</code>) – Optional file name.
- **raw** (<code>object | None</code>) – Optional underlying TL object.
- **access_hash** (<code>int | None</code>) – Optional Telegram media access hash.
- **file_reference** (<code>bytes | None</code>) – Optional opaque reference that Telegram may require to fetch the media.
- **dc_id** (<code>int | None</code>) – Optional datacenter that hosts the media.
- **location** (<code>object | None</code>) – Optional low-level download location.
- **protected** (<code>bool</code>) – Whether the client knows this attachment is restricted to in-memory viewing.
