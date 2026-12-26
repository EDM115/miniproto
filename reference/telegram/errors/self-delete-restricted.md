# SELF_DELETE_RESTRICTED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/self-delete-restricted/

Business bots can't delete messages just for the user, `revoke` **must** be set.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.deleteMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/delete-messages.md)

## Python error class

```python
from miniproto.errors import SelfDeleteRestricted
```

Public access: `miniproto.errors.SelfDeleteRestricted`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
