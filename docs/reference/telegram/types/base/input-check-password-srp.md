---
title: "inputCheckPasswordSRP"
description: "Telegram type inputCheckPasswordSRP returning InputCheckPasswordSRP."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputCheckPasswordSRP"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xd27ff082"
---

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

[`InputCheckPasswordSRP`](/reference/telegram/types/results/input-check-password-srp/)

## Relationships

- Result family: [`InputCheckPasswordSRP`](/reference/telegram/types/results/input-check-password-srp/)
- Related constructors: [`inputCheckPasswordEmpty`](/reference/telegram/types/base/input-check-password-empty/)
- Accepted by: [`account.deleteAccount()`](/reference/telegram/functions/account/delete-account/), [`account.getPasswordSettings()`](/reference/telegram/functions/account/get-password-settings/), [`account.getTmpPassword()`](/reference/telegram/functions/account/get-tmp-password/), [`account.updatePasswordSettings()`](/reference/telegram/functions/account/update-password-settings/), [`auth.checkPassword()`](/reference/telegram/functions/auth/check-password/), [`messages.editChatCreator()`](/reference/telegram/functions/messages/edit-chat-creator/), [`messages.getBotCallbackAnswer()`](/reference/telegram/functions/messages/get-bot-callback-answer/), [`payments.getStarsRevenueWithdrawalUrl()`](/reference/telegram/functions/payments/get-stars-revenue-withdrawal-url/), [`wallet.disableBackup()`](/reference/telegram/functions/wallet/disable-backup/), [`wallet.exportSecretPhrase()`](/reference/telegram/functions/wallet/export-secret-phrase/), [`wallet.replaceWallet()`](/reference/telegram/functions/wallet/replace-wallet/)

[Schema sources](/reference/telegram/#provenance)
