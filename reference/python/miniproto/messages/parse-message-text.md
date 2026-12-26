# miniproto.messages.parse_message_text()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/messages/parse-message-text/

## `miniproto.messages.parse_message_text()`

```python
parse_message_text(text: str, parse_mode: str | None = None) -> ParsedMessageText
```

Render the supported lightweight Markdown delimiters into MTProto entities.

**Parameters:**

- **text** (<code>str</code>) – Source message text. In Markdown mode, a backslash outside a delimited span escapes the next character.
- **parse_mode** (<code>str | None</code>) – `markdown`, `markdown-lite` or `md` parses `**bold**`, `__italic__`, inline backticks and triple-backtick blocks without nesting or language tags. `None`, an empty spelling, `plain`, `text` and `none` preserve text verbatim.

**Returns:**

- <code>[ParsedMessageText](https://edm115.github.io/miniproto/reference/python/miniproto/messages/parsedmessagetext.md)</code> – Rendered text and entities whose offsets and lengths use UTF-16 code units. Trailing whitespace remains in the text but is excluded from each entity's length.

**Raises:**

- <code>ValueError</code> – If `parse_mode` is not a supported spelling.
