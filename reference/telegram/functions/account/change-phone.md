# account.changePhone()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/change-phone/

## Signature

```tl
account.changePhone#70c32edb phone_number:string phone_code_hash:string phone_code:string = User;
```

## Result type

`User`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| phone_number | string | — | — |  |
| phone_code_hash | string | — | — |  |
| phone_code | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountChangePhone
```

Public access: `miniproto.raw.functions.AccountChangePhone`.

## Result family

[`User`](https://edm115.github.io/miniproto/reference/telegram/types/results/user.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`PHONE_CODE_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-code-empty.md) | phone_code is missing. |
| 400 | [`PHONE_CODE_EXPIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-code-expired.md) | The phone code you provided has expired. |
| 400 | [`PHONE_CODE_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-code-invalid.md) | The provided phone code is invalid. |
| 400 | [`PHONE_NUMBER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-number-invalid.md) | The phone number is invalid. |
| 400 | [`PHONE_NUMBER_OCCUPIED`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-number-occupied.md) | The phone number is already in use. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 406 | [`PHONE_NUMBER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-number-invalid-406.md) | The phone number is invalid. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`User`](https://edm115.github.io/miniproto/reference/telegram/types/results/user.md)
Known selected constructors: [`user`](https://edm115.github.io/miniproto/reference/telegram/types/base/user.md), [`userEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-empty.md)

## Related methods

[`account.updateProfile()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-profile.md), [`account.updateUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-username.md), [`bots.createBot()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/create-bot.md), [`bots.getAdminedBots()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-admined-bots.md), [`bots.setBotSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/set-bot-settings.md), [`channels.getMessageAuthor()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-message-author.md), [`contacts.importContactToken()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/import-contact-token.md), [`contacts.importNoPaidMessagesToken()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/import-no-paid-messages-token.md), [`messages.getFutureChatCreatorAfterLeave()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-future-chat-creator-after-leave.md), [`users.getUsers()`](https://edm115.github.io/miniproto/reference/telegram/functions/users/get-users.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
