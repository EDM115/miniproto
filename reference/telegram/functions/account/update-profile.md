# account.updateProfile()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/update-profile/

## Signature

```tl
account.updateProfile#78515775 flags:# first_name:flags.0?string last_name:flags.1?string about:flags.2?string = User;
```

## Result type

`User`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| first_name | flags.0?string | flags.0 | — |  |
| last_name | flags.1?string | flags.1 | — |  |
| about | flags.2?string | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| first_name | 0 | Controlled by `flags`; present when this bit is set. |
| last_name | 1 | Controlled by `flags`; present when this bit is set. |
| about | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import AccountUpdateProfile
```

Public access: `miniproto.raw.functions.AccountUpdateProfile`.

## Result family

[`User`](https://edm115.github.io/miniproto/reference/telegram/types/results/user.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`ABOUT_TOO_LONG`](https://edm115.github.io/miniproto/reference/telegram/errors/about-too-long.md) | About string too long. |
| 400 | [`BUSINESS_CONNECTION_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-invalid.md) | The `connection_id` passed to the wrapping [invokeWithBusinessConnection](https://core.telegram.org/api/business) call is invalid. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`FIRSTNAME_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/firstname-invalid.md) | The first name is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`User`](https://edm115.github.io/miniproto/reference/telegram/types/results/user.md)
Known selected constructors: [`user`](https://edm115.github.io/miniproto/reference/telegram/types/base/user.md), [`userEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-empty.md)

## Related methods

[`account.changePhone()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/change-phone.md), [`account.updateUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-username.md), [`bots.createBot()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/create-bot.md), [`bots.getAdminedBots()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-admined-bots.md), [`bots.setBotSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/set-bot-settings.md), [`channels.getMessageAuthor()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-message-author.md), [`contacts.importContactToken()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/import-contact-token.md), [`contacts.importNoPaidMessagesToken()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/import-no-paid-messages-token.md), [`messages.getFutureChatCreatorAfterLeave()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-future-chat-creator-after-leave.md), [`users.getUsers()`](https://edm115.github.io/miniproto/reference/telegram/functions/users/get-users.md)

## Availability evidence

- business supported
- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
