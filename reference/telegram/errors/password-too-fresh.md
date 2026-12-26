# PASSWORD_TOO_FRESH_%d

Source: https://edm115.github.io/miniproto/reference/telegram/errors/password-too-fresh/

The password was modified less than 24 hours ago, try again in %d seconds.

## Error details

- code: 400
- parameterized: yes
- mapped methods: `channels.editCreator` (unavailable in this API snapshot), [`messages.editChatCreator()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-chat-creator.md), [`payments.getStarGiftWithdrawalUrl()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-star-gift-withdrawal-url.md), [`payments.getStarsRevenueWithdrawalUrl()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-stars-revenue-withdrawal-url.md), `stats.getBroadcastRevenueWithdrawalUrl` (unavailable in this API snapshot)

## Python error class

```python
from miniproto.errors import PasswordTooFresh
```

Public access: `miniproto.errors.PasswordTooFresh`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
