# CHATLINK_SLUG_EXPIRED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/chatlink-slug-expired/

The specified [business chat link](https://core.telegram.org/api/business#business-chat-links) has expired.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.deleteBusinessChatLink()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/delete-business-chat-link.md), [`account.resolveBusinessChatLink()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/resolve-business-chat-link.md)

## Python error class

```python
from miniproto.errors import ChatlinkSlugExpired
```

Public access: `miniproto.errors.ChatlinkSlugExpired`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
