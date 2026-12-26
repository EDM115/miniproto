# account.getTmpPassword()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/get-tmp-password/

## Signature

```tl
account.getTmpPassword#449e0b51 password:InputCheckPasswordSRP period:int = account.TmpPassword;
```

## Result type

`account.TmpPassword`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| password | InputCheckPasswordSRP | — | — |  |
| period | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountGetTmpPassword
```

Public access: `miniproto.raw.functions.AccountGetTmpPassword`.

## Result family

[`account.TmpPassword`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-tmp-password.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`PASSWORD_HASH_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/password-hash-invalid.md) | The provided password hash is invalid. |
| 400 | [`SRP_A_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/srp-a-invalid.md) | The specified inputCheckPasswordSRP.A value is invalid. |
| 400 | [`TMP_PASSWORD_DISABLED`](https://edm115.github.io/miniproto/reference/telegram/errors/tmp-password-disabled.md) | The temporary password is disabled. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputCheckPasswordSRP`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-check-password-srp.md)
Known selected constructors: [`inputCheckPasswordEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-check-password-empty.md), [`inputCheckPasswordSRP`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-check-password-srp.md)

## Returned types

[`account.TmpPassword`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-tmp-password.md)
Known selected constructors: [`account.tmpPassword`](https://edm115.github.io/miniproto/reference/telegram/types/account/tmp-password.md)

## Related methods

[`account.deleteAccount()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/delete-account.md), [`account.getPasswordSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-password-settings.md), [`account.updatePasswordSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-password-settings.md), [`auth.checkPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/check-password.md), [`messages.editChatCreator()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-chat-creator.md), [`messages.getBotCallbackAnswer()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-bot-callback-answer.md), [`payments.getStarsRevenueWithdrawalUrl()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-stars-revenue-withdrawal-url.md), [`wallet.disableBackup()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/disable-backup.md), [`wallet.exportSecretPhrase()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/export-secret-phrase.md), [`wallet.replaceWallet()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/replace-wallet.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
