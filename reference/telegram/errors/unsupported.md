# UNSUPPORTED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/unsupported/

`require_payment` cannot be *set* by users, only by monoforums: users must instead use the [inputPrivacyKeyNoPaidMessages](https://core.telegram.org/constructor/inputPrivacyKeyNoPaidMessages) privacy setting to remove a previously added exemption.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.toggleNoPaidMessagesException()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/toggle-no-paid-messages-exception.md)

## Python error class

```python
from miniproto.errors import Unsupported
```

Public access: `miniproto.errors.Unsupported`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
