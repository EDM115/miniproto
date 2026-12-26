# 2FA_CONFIRM_WAIT_%d

Source: https://edm115.github.io/miniproto/reference/telegram/errors/2-fa-confirm-wait/

Since this account is active and protected by a 2FA password, we will delete it in 1 week for security purposes. You can cancel this process at any time, you'll be able to reset your account in %d seconds.

## Error details

- code: 420
- parameterized: yes
- mapped methods: [`account.deleteAccount()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/delete-account.md)

## Python error class

```python
from miniproto.errors import TwoFaConfirmWait
```

Public access: `miniproto.errors.TwoFaConfirmWait`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
