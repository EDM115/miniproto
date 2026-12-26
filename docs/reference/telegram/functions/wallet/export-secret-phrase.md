---
title: "wallet.exportSecretPhrase"
description: "Telegram function wallet.exportSecretPhrase() returning wallet.SecretPhraseParts."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "wallet.exportSecretPhrase"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0x9077c9ac"
---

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

[`wallet.SecretPhraseParts`](/reference/telegram/types/results/wallet-secret-phrase-parts/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

[`InputCheckPasswordSRP`](/reference/telegram/types/results/input-check-password-srp/)
Known selected constructors: [`inputCheckPasswordEmpty`](/reference/telegram/types/base/input-check-password-empty/), [`inputCheckPasswordSRP`](/reference/telegram/types/base/input-check-password-srp/)

## Returned types

[`wallet.SecretPhraseParts`](/reference/telegram/types/results/wallet-secret-phrase-parts/)
Known selected constructors: [`wallet.secretPhraseParts`](/reference/telegram/types/wallet/secret-phrase-parts/)

## Related methods

[`account.deleteAccount()`](/reference/telegram/functions/account/delete-account/), [`account.getPasswordSettings()`](/reference/telegram/functions/account/get-password-settings/), [`account.getTmpPassword()`](/reference/telegram/functions/account/get-tmp-password/), [`account.updatePasswordSettings()`](/reference/telegram/functions/account/update-password-settings/), [`auth.checkPassword()`](/reference/telegram/functions/auth/check-password/), [`messages.editChatCreator()`](/reference/telegram/functions/messages/edit-chat-creator/), [`messages.getBotCallbackAnswer()`](/reference/telegram/functions/messages/get-bot-callback-answer/), [`payments.getStarsRevenueWithdrawalUrl()`](/reference/telegram/functions/payments/get-stars-revenue-withdrawal-url/), [`wallet.disableBackup()`](/reference/telegram/functions/wallet/disable-backup/), [`wallet.replaceWallet()`](/reference/telegram/functions/wallet/replace-wallet/)

[Schema sources](/reference/telegram/#provenance)
