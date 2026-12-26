---
title: "miniproto.session.strings.export_session_string"
description: "Export a typed or decoded session record in a portable bearer format."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.session.strings.export_session_string"
source_path: "src/miniproto/session/strings.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/session/strings.py#L84"
aliases: ["miniproto.export_session_string","miniproto.session.export_session_string"]
module: "miniproto.session.strings"
---

## `miniproto.session.strings.export_session_string()`

```python
export_session_string(record_or_mapping: SessionRecord | Mapping[str, Any], *, format: Literal['miniproto', 'telethon', 'pyrogram'] = 'miniproto', passphrase: str | bytes | None = None, api_id: int | None = None, test_mode: bool | None = None) -> SessionString
```

Export a typed or decoded session record in a portable bearer format.

**Parameters:**

- **record_or_mapping** (<code>[SessionRecord](/reference/python/miniproto/session/models/sessionrecord/) | Mapping[str, Any]</code>) – A validated record or an already decoded record mapping.
- **format** (<code>Literal['miniproto', 'telethon', 'pyrogram']</code>) – Native `miniproto` (default), `telethon` or `pyrogram`.
- **passphrase** (<code>str | bytes | None</code>) – Optional native-only authenticated encryption using scrypt and AES-256-GCM.
- **api_id** (<code>int | None</code>) – Required for Pyrogram when absent from record metadata.
- **test_mode** (<code>bool | None</code>) – Required for Pyrogram when absent from record metadata.

**Returns:**

- <code>[SessionString](/reference/python/miniproto/session/strings/sessionstring/)</code> – A bearer session string whose `repr` redacts its contents.

**Raises:**

- <code>[SessionEnvelopeError](/reference/python/miniproto/errors/sessionenvelopeerror/)</code> – If data, authentication material, limits or format options are invalid.
- <code>TypeError</code> – If the input is neither a record nor mapping, or native export encounters an unsupported nested value.

A native passphrase protects the payload with scrypt and AES-256-GCM. Plain native, Telethon and Pyrogram outputs expose the contained bearer credentials. Use `Client.export_session_string` to export async storage. This function accepts already loaded state.
