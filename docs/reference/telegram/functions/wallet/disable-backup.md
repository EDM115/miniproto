---
title: "wallet.disableBackup"
description: "Telegram function wallet.disableBackup() returning WalletState."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "wallet.disableBackup"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0x0b0bf0da"
---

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

[`WalletState`](/reference/telegram/types/results/wallet-state/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

[`InputCheckPasswordSRP`](/reference/telegram/types/results/input-check-password-srp/), [`WalletOwnershipProof`](/reference/telegram/types/results/wallet-ownership-proof/)
Known selected constructors: [`inputCheckPasswordEmpty`](/reference/telegram/types/base/input-check-password-empty/), [`inputCheckPasswordSRP`](/reference/telegram/types/base/input-check-password-srp/), [`walletOwnershipProof`](/reference/telegram/types/base/wallet-ownership-proof/)

## Returned types

[`WalletState`](/reference/telegram/types/results/wallet-state/)
Known selected constructors: [`walletState`](/reference/telegram/types/base/wallet-state/), [`walletStateEmpty`](/reference/telegram/types/base/wallet-state-empty/)

## Related methods

[`account.deleteAccount()`](/reference/telegram/functions/account/delete-account/), [`account.getPasswordSettings()`](/reference/telegram/functions/account/get-password-settings/), [`account.getTmpPassword()`](/reference/telegram/functions/account/get-tmp-password/), [`account.updatePasswordSettings()`](/reference/telegram/functions/account/update-password-settings/), [`auth.checkPassword()`](/reference/telegram/functions/auth/check-password/), [`messages.editChatCreator()`](/reference/telegram/functions/messages/edit-chat-creator/), [`messages.getBotCallbackAnswer()`](/reference/telegram/functions/messages/get-bot-callback-answer/), [`payments.getStarsRevenueWithdrawalUrl()`](/reference/telegram/functions/payments/get-stars-revenue-withdrawal-url/), [`wallet.enableBackup()`](/reference/telegram/functions/wallet/enable-backup/), [`wallet.exportSecretPhrase()`](/reference/telegram/functions/wallet/export-secret-phrase/), [`wallet.getState()`](/reference/telegram/functions/wallet/get-state/), [`wallet.replaceWallet()`](/reference/telegram/functions/wallet/replace-wallet/)

[Schema sources](/reference/telegram/#provenance)
