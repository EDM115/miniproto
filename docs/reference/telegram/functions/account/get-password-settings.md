---
title: "account.getPasswordSettings"
description: "Telegram function account.getPasswordSettings() returning account.PasswordSettings."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.getPasswordSettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x9cd4eaf9"
---

## Signature

```tl
account.getPasswordSettings#9cd4eaf9 password:InputCheckPasswordSRP = account.PasswordSettings;
```

## Result type

`account.PasswordSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| password | InputCheckPasswordSRP | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountGetPasswordSettings
```

Public access: `miniproto.raw.functions.AccountGetPasswordSettings`.

## Result family

[`account.PasswordSettings`](/reference/telegram/types/results/account-password-settings/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`PASSWORD_HASH_INVALID`](/reference/telegram/errors/password-hash-invalid/) | The provided password hash is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputCheckPasswordSRP`](/reference/telegram/types/results/input-check-password-srp/)
Known selected constructors: [`inputCheckPasswordEmpty`](/reference/telegram/types/base/input-check-password-empty/), [`inputCheckPasswordSRP`](/reference/telegram/types/base/input-check-password-srp/)

## Returned types

[`account.PasswordSettings`](/reference/telegram/types/results/account-password-settings/)
Known selected constructors: [`account.passwordSettings`](/reference/telegram/types/account/password-settings/)

## Related methods

[`account.deleteAccount()`](/reference/telegram/functions/account/delete-account/), [`account.getTmpPassword()`](/reference/telegram/functions/account/get-tmp-password/), [`account.updatePasswordSettings()`](/reference/telegram/functions/account/update-password-settings/), [`auth.checkPassword()`](/reference/telegram/functions/auth/check-password/), [`messages.editChatCreator()`](/reference/telegram/functions/messages/edit-chat-creator/), [`messages.getBotCallbackAnswer()`](/reference/telegram/functions/messages/get-bot-callback-answer/), [`payments.getStarsRevenueWithdrawalUrl()`](/reference/telegram/functions/payments/get-stars-revenue-withdrawal-url/), [`wallet.disableBackup()`](/reference/telegram/functions/wallet/disable-backup/), [`wallet.exportSecretPhrase()`](/reference/telegram/functions/wallet/export-secret-phrase/), [`wallet.replaceWallet()`](/reference/telegram/functions/wallet/replace-wallet/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
