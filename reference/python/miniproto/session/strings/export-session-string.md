# miniproto.session.strings.export_session_string()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/strings/export-session-string/

## `miniproto.session.strings.export_session_string()`

```python
export_session_string(record_or_mapping: SessionRecord | Mapping[str, Any], *, format: Literal['miniproto', 'telethon', 'pyrogram'] = 'miniproto', passphrase: str | bytes | None = None, api_id: int | None = None, test_mode: bool | None = None) -> SessionString
```

Export a typed or decoded session record in a portable bearer format.

**Parameters:**

- **record_or_mapping** (<code>[SessionRecord](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/sessionrecord.md) | Mapping[str, Any]</code>) – A validated record or an already decoded record mapping.
- **format** (<code>Literal['miniproto', 'telethon', 'pyrogram']</code>) – Native `miniproto` (default), `telethon` or `pyrogram`.
- **passphrase** (<code>str | bytes | None</code>) – Optional native-only authenticated encryption using scrypt and AES-256-GCM.
- **api_id** (<code>int | None</code>) – Required for Pyrogram when absent from record metadata.
- **test_mode** (<code>bool | None</code>) – Required for Pyrogram when absent from record metadata.

**Returns:**

- <code>[SessionString](https://edm115.github.io/miniproto/reference/python/miniproto/session/strings/sessionstring.md)</code> – A bearer session string whose `repr` redacts its contents.

**Raises:**

- <code>[SessionEnvelopeError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/sessionenvelopeerror.md)</code> – If data, authentication material, limits or format options are invalid.
- <code>TypeError</code> – If the input is neither a record nor mapping, or native export encounters an unsupported nested value.

A native passphrase protects the payload with scrypt and AES-256-GCM. Plain native, Telethon and Pyrogram outputs expose the contained bearer credentials. Use `Client.export_session_string` to export async storage. This function accepts already loaded state.
