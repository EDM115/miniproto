# account.updateUsername()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/update-username/

## Signature

```tl
account.updateUsername#3e0bdd7c username:string = User;
```

## Result type

`User`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| username | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountUpdateUsername
```

Public access: `miniproto.raw.functions.AccountUpdateUsername`.

## Result family

[`User`](https://edm115.github.io/miniproto/reference/telegram/types/results/user.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`USERNAME_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/username-invalid.md) | The provided username is not valid. |
| 400 | [`USERNAME_NOT_MODIFIED`](https://edm115.github.io/miniproto/reference/telegram/errors/username-not-modified.md) | The username was not modified. |
| 400 | [`USERNAME_OCCUPIED`](https://edm115.github.io/miniproto/reference/telegram/errors/username-occupied.md) | The provided username is already occupied. |
| 400 | [`USERNAME_PURCHASE_AVAILABLE`](https://edm115.github.io/miniproto/reference/telegram/errors/username-purchase-available.md) | The specified username can be purchased on https://fragment.com. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`User`](https://edm115.github.io/miniproto/reference/telegram/types/results/user.md)
Known selected constructors: [`user`](https://edm115.github.io/miniproto/reference/telegram/types/base/user.md), [`userEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-empty.md)

## Related methods

[`account.changePhone()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/change-phone.md), [`account.updateProfile()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-profile.md), [`bots.createBot()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/create-bot.md), [`bots.getAdminedBots()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-admined-bots.md), [`bots.setBotSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/set-bot-settings.md), [`channels.getMessageAuthor()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-message-author.md), [`contacts.importContactToken()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/import-contact-token.md), [`contacts.importNoPaidMessagesToken()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/import-no-paid-messages-token.md), [`messages.getFutureChatCreatorAfterLeave()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-future-chat-creator-after-leave.md), [`users.getUsers()`](https://edm115.github.io/miniproto/reference/telegram/functions/users/get-users.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
