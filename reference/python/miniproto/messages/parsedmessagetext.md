# miniproto.messages.ParsedMessageText

Source: https://edm115.github.io/miniproto/reference/python/miniproto/messages/parsedmessagetext/

## `miniproto.messages.ParsedMessageText`

```python
ParsedMessageText(text: str, entities: tuple[object, ...] = ()) -> None
```

Rendered message text and UTF-16-indexed MTProto entities.

**Attributes:**

- **text** (<code>str</code>) – Rendered text after supported delimiters and escapes are removed.
- **entities** (<code>tuple[object, ...]</code>) – Immutable entities whose offsets and lengths are UTF-16 code units.
