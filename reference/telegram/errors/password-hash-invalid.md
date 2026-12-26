# PASSWORD_HASH_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/password-hash-invalid/

The provided password hash is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: `account.checkPassword` (unavailable in this API snapshot), [`account.deleteAccount()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/delete-account.md), [`account.getPasswordSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-password-settings.md), [`account.getTmpPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-tmp-password.md), [`account.updatePasswordSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-password-settings.md), [`auth.checkPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/check-password.md), `channels.editCreator` (unavailable in this API snapshot), [`messages.editChatCreator()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-chat-creator.md), [`payments.getStarGiftWithdrawalUrl()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-star-gift-withdrawal-url.md), [`payments.getStarsRevenueWithdrawalUrl()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-stars-revenue-withdrawal-url.md), `stats.getBroadcastRevenueWithdrawalUrl` (unavailable in this API snapshot)

## Python error class

```python
from miniproto.errors import PasswordHashInvalid
```

Public access: `miniproto.errors.PasswordHashInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
