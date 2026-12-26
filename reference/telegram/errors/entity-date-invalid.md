# ENTITY_DATE_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/entity-date-invalid/

One of the passed messageEntityFormattedDate objects has an invalid date: the allowed value ranges from `0` to the current date plus 1098 days (`time()+1098*86400`).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md)

## Python error class

```python
from miniproto.errors import EntityDateInvalid
```

Public access: `miniproto.errors.EntityDateInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
