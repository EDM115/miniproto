# miniproto.types.NewMessage

Source: https://edm115.github.io/miniproto/reference/python/miniproto/types/newmessage/

## `miniproto.types.NewMessage`

```python
NewMessage(date: datetime = _utc_now(), raw: object | None = None, message: Message | None = None, metadata: dict[str, Any] = dict()) -> None
```

Bases: <code>[Update](https://edm115.github.io/miniproto/reference/python/miniproto/types/update.md)</code>

Update emitted for a newly received message.

**Attributes:**

- **date** (<code>datetime</code>) – Inherited update timestamp, generated as current UTC time when omitted.
- **raw** (<code>object | None</code>) – Inherited optional original Telegram TL object.
- **message** (<code>[Message](https://edm115.github.io/miniproto/reference/python/miniproto/types/message.md) | None</code>) – Converted message including normalized media and formatting entities when supplied.
- **metadata** (<code>dict[str, Any]</code>) – Additional update-specific values.
