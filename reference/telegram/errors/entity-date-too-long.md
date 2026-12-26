# ENTITY_DATE_TOO_LONG

Source: https://edm115.github.io/miniproto/reference/telegram/errors/entity-date-too-long/

The maximum text span that can be covered by a date entity is 31 UTF-16 code units if any of the date formatting flags is set, or 127 UTF-16 code units without.  .

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md)

## Python error class

```python
from miniproto.errors import EntityDateTooLong
```

Public access: `miniproto.errors.EntityDateTooLong`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
