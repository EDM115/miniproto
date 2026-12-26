# inputCheckPasswordSRP

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-check-password-srp/

## Signature

```tl
inputCheckPasswordSRP#d27ff082 srp_id:long A:bytes M1:bytes = InputCheckPasswordSRP;
```

## Result type

`InputCheckPasswordSRP`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| srp_id | long | — | — |  |
| A | bytes | — | — |  |
| M1 | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputCheckPasswordSRP
```

Public access: `miniproto.raw.types.InputCheckPasswordSRP`.

## Result family

[`InputCheckPasswordSRP`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-check-password-srp.md)

## Relationships

- Result family: [`InputCheckPasswordSRP`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-check-password-srp.md)
- Related constructors: [`inputCheckPasswordEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-check-password-empty.md)
- Accepted by: [`account.deleteAccount()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/delete-account.md), [`account.getPasswordSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-password-settings.md), [`account.getTmpPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-tmp-password.md), [`account.updatePasswordSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-password-settings.md), [`auth.checkPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/check-password.md), [`messages.editChatCreator()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-chat-creator.md), [`messages.getBotCallbackAnswer()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-bot-callback-answer.md), [`payments.getStarsRevenueWithdrawalUrl()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-stars-revenue-withdrawal-url.md), [`wallet.disableBackup()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/disable-backup.md), [`wallet.exportSecretPhrase()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/export-secret-phrase.md), [`wallet.replaceWallet()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/replace-wallet.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
