---
title: "wallet.replaceWallet"
description: "Telegram function wallet.replaceWallet() returning WalletState."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "wallet.replaceWallet"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0xd8c72eec"
---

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

[`WalletState`](/reference/telegram/types/results/wallet-state/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

[`InputCheckPasswordSRP`](/reference/telegram/types/results/input-check-password-srp/), [`InputWalletReplacement`](/reference/telegram/types/results/input-wallet-replacement/)
Known selected constructors: [`inputCheckPasswordEmpty`](/reference/telegram/types/base/input-check-password-empty/), [`inputCheckPasswordSRP`](/reference/telegram/types/base/input-check-password-srp/), [`inputWalletImported`](/reference/telegram/types/base/input-wallet-imported/), [`inputWalletNew`](/reference/telegram/types/base/input-wallet-new/)

## Returned types

[`WalletState`](/reference/telegram/types/results/wallet-state/)
Known selected constructors: [`walletState`](/reference/telegram/types/base/wallet-state/), [`walletStateEmpty`](/reference/telegram/types/base/wallet-state-empty/)

## Related methods

[`account.deleteAccount()`](/reference/telegram/functions/account/delete-account/), [`account.getPasswordSettings()`](/reference/telegram/functions/account/get-password-settings/), [`account.getTmpPassword()`](/reference/telegram/functions/account/get-tmp-password/), [`account.updatePasswordSettings()`](/reference/telegram/functions/account/update-password-settings/), [`auth.checkPassword()`](/reference/telegram/functions/auth/check-password/), [`messages.editChatCreator()`](/reference/telegram/functions/messages/edit-chat-creator/), [`messages.getBotCallbackAnswer()`](/reference/telegram/functions/messages/get-bot-callback-answer/), [`payments.getStarsRevenueWithdrawalUrl()`](/reference/telegram/functions/payments/get-stars-revenue-withdrawal-url/), [`wallet.disableBackup()`](/reference/telegram/functions/wallet/disable-backup/), [`wallet.enableBackup()`](/reference/telegram/functions/wallet/enable-backup/), [`wallet.exportSecretPhrase()`](/reference/telegram/functions/wallet/export-secret-phrase/), [`wallet.getState()`](/reference/telegram/functions/wallet/get-state/)

[Schema sources](/reference/telegram/#provenance)
