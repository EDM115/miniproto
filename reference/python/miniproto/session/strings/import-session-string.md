# miniproto.session.strings.import_session_string()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/strings/import-session-string/

## `miniproto.session.strings.import_session_string()`

```python
import_session_string(value: str, *, format: SessionStringFormat = 'auto', passphrase: str | bytes | None = None) -> SessionRecord
```

Import a native, Telethon v1 or Pyrogram string into a validated record.

**Parameters:**

- **value** (<code>str</code>) – Bearer session string; it is parsed without stripping characters.
- **format** (<code>[SessionStringFormat](https://edm115.github.io/miniproto/reference/python/miniproto/session/strings/sessionstringformat.md)</code>) – Explicit format or `auto` detection from strict wire shapes.
- **passphrase** (<code>str | bytes | None</code>) – Required only for protected native miniproto strings.

**Returns:**

- <code>[SessionRecord](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/sessionrecord.md)</code> – A normalized session record. Foreign formats set bootstrap metadata.

**Raises:**

- <code>[SessionEnvelopeError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/sessionenvelopeerror.md)</code> – If the string, envelope, protected-native authentication or format is invalid.
- <code>TypeError</code> – If `value` is not a string.
- <code>ValueError</code> – If a native payload's datetime marker contains an invalid ISO timestamp.
