# wallet.disableBackup()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/wallet/disable-backup/

## Signature

```tl
wallet.disableBackup#0b0bf0da flags:# password:flags.0?InputCheckPasswordSRP new_public_key:flags.1?bytes proof:flags.2?WalletOwnershipProof = WalletState;
```

## Result type

`WalletState`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| password | flags.0?InputCheckPasswordSRP | flags.0 | — |  |
| new_public_key | flags.1?bytes | flags.1 | — |  |
| proof | flags.2?WalletOwnershipProof | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| password | 0 | Controlled by `flags`; present when this bit is set. |
| new_public_key | 1 | Controlled by `flags`; present when this bit is set. |
| proof | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import WalletDisableBackup
```

Public access: `miniproto.raw.functions.WalletDisableBackup`.

## Result family

[`WalletState`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-state.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

[`InputCheckPasswordSRP`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-check-password-srp.md), [`WalletOwnershipProof`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-ownership-proof.md)
Known selected constructors: [`inputCheckPasswordEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-check-password-empty.md), [`inputCheckPasswordSRP`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-check-password-srp.md), [`walletOwnershipProof`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-ownership-proof.md)

## Returned types

[`WalletState`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-state.md)
Known selected constructors: [`walletState`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-state.md), [`walletStateEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-state-empty.md)

## Related methods

[`account.deleteAccount()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/delete-account.md), [`account.getPasswordSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-password-settings.md), [`account.getTmpPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-tmp-password.md), [`account.updatePasswordSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-password-settings.md), [`auth.checkPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/check-password.md), [`messages.editChatCreator()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-chat-creator.md), [`messages.getBotCallbackAnswer()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-bot-callback-answer.md), [`payments.getStarsRevenueWithdrawalUrl()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-stars-revenue-withdrawal-url.md), [`wallet.enableBackup()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/enable-backup.md), [`wallet.exportSecretPhrase()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/export-secret-phrase.md), [`wallet.getState()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/get-state.md), [`wallet.replaceWallet()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/replace-wallet.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
