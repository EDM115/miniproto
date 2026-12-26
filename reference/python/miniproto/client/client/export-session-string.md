# miniproto.client.Client.export_session_string()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/client/client/export-session-string/

## `miniproto.client.Client.export_session_string()`

```python
export_session_string(*, format: Literal['miniproto', 'telethon', 'pyrogram'] = 'miniproto', passphrase: str | bytes | None = None) -> SessionString
```

Export the current stored session as a portable bearer-secret string.

**Parameters:**

- **format** (<code>Literal['miniproto', 'telethon', 'pyrogram']</code>) – Portable session-string dialect, defaulting to miniproto's native format.
- **passphrase** (<code>str | bytes | None</code>) – Optional protection for native miniproto output. Telethon and Pyrogram output reject passphrases.

**Returns:**

- <code>[SessionString](https://edm115.github.io/miniproto/reference/python/miniproto/session/strings/sessionstring.md)</code> – A `SessionString` whose `repr` is redacted. Printing or converting it to ordinary text still exposes its contents.

**Raises:**

- <code>ValueError</code> – If no session payload is stored.
- <code>[SessionEnvelopeError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/sessionenvelopeerror.md)</code> – If the selected format lacks required state or rejects the supplied options.

<details class="security" open markdown="1">
<summary>Security</summary>

The returned value contains bearer credentials, optionally protected by a native-format passphrase. Avoid logging or exposing it.

</details>
