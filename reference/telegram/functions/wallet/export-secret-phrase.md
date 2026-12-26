# wallet.exportSecretPhrase()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/wallet/export-secret-phrase/

## Signature

```tl
wallet.exportSecretPhrase#9077c9ac flags:# password:flags.0?InputCheckPasswordSRP = wallet.SecretPhraseParts;
```

## Result type

`wallet.SecretPhraseParts`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| password | flags.0?InputCheckPasswordSRP | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| password | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import WalletExportSecretPhrase
```

Public access: `miniproto.raw.functions.WalletExportSecretPhrase`.

## Result family

[`wallet.SecretPhraseParts`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-secret-phrase-parts.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

[`InputCheckPasswordSRP`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-check-password-srp.md)
Known selected constructors: [`inputCheckPasswordEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-check-password-empty.md), [`inputCheckPasswordSRP`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-check-password-srp.md)

## Returned types

[`wallet.SecretPhraseParts`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-secret-phrase-parts.md)
Known selected constructors: [`wallet.secretPhraseParts`](https://edm115.github.io/miniproto/reference/telegram/types/wallet/secret-phrase-parts.md)

## Related methods

[`account.deleteAccount()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/delete-account.md), [`account.getPasswordSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-password-settings.md), [`account.getTmpPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-tmp-password.md), [`account.updatePasswordSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-password-settings.md), [`auth.checkPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/check-password.md), [`messages.editChatCreator()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-chat-creator.md), [`messages.getBotCallbackAnswer()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-bot-callback-answer.md), [`payments.getStarsRevenueWithdrawalUrl()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-stars-revenue-withdrawal-url.md), [`wallet.disableBackup()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/disable-backup.md), [`wallet.replaceWallet()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/replace-wallet.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
