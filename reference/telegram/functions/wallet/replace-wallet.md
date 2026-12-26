# wallet.replaceWallet()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/wallet/replace-wallet/

## Signature

```tl
wallet.replaceWallet#d8c72eec flags:# wallet:InputWalletReplacement password:flags.0?InputCheckPasswordSRP = WalletState;
```

## Result type

`WalletState`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| wallet | InputWalletReplacement | — | — |  |
| password | flags.0?InputCheckPasswordSRP | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| password | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import WalletReplaceWallet
```

Public access: `miniproto.raw.functions.WalletReplaceWallet`.

## Result family

[`WalletState`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-state.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

[`InputCheckPasswordSRP`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-check-password-srp.md), [`InputWalletReplacement`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-wallet-replacement.md)
Known selected constructors: [`inputCheckPasswordEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-check-password-empty.md), [`inputCheckPasswordSRP`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-check-password-srp.md), [`inputWalletImported`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-wallet-imported.md), [`inputWalletNew`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-wallet-new.md)

## Returned types

[`WalletState`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-state.md)
Known selected constructors: [`walletState`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-state.md), [`walletStateEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-state-empty.md)

## Related methods

[`account.deleteAccount()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/delete-account.md), [`account.getPasswordSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-password-settings.md), [`account.getTmpPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-tmp-password.md), [`account.updatePasswordSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-password-settings.md), [`auth.checkPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/check-password.md), [`messages.editChatCreator()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-chat-creator.md), [`messages.getBotCallbackAnswer()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-bot-callback-answer.md), [`payments.getStarsRevenueWithdrawalUrl()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-stars-revenue-withdrawal-url.md), [`wallet.disableBackup()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/disable-backup.md), [`wallet.enableBackup()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/enable-backup.md), [`wallet.exportSecretPhrase()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/export-secret-phrase.md), [`wallet.getState()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/get-state.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
