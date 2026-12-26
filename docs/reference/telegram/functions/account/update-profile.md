---
title: "account.updateProfile"
description: "Telegram function account.updateProfile() returning User."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.updateProfile"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x78515775"
---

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

[`User`](/reference/telegram/types/results/user/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`ABOUT_TOO_LONG`](/reference/telegram/errors/about-too-long/) | About string too long. |
| 400 | [`BUSINESS_CONNECTION_INVALID`](/reference/telegram/errors/business-connection-invalid/) | The `connection_id` passed to the wrapping [invokeWithBusinessConnection](https://core.telegram.org/api/business) call is invalid. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`FIRSTNAME_INVALID`](/reference/telegram/errors/firstname-invalid/) | The first name is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`User`](/reference/telegram/types/results/user/)
Known selected constructors: [`user`](/reference/telegram/types/base/user/), [`userEmpty`](/reference/telegram/types/base/user-empty/)

## Related methods

[`account.changePhone()`](/reference/telegram/functions/account/change-phone/), [`account.updateUsername()`](/reference/telegram/functions/account/update-username/), [`bots.createBot()`](/reference/telegram/functions/bots/create-bot/), [`bots.getAdminedBots()`](/reference/telegram/functions/bots/get-admined-bots/), [`bots.setBotSettings()`](/reference/telegram/functions/bots/set-bot-settings/), [`channels.getMessageAuthor()`](/reference/telegram/functions/channels/get-message-author/), [`contacts.importContactToken()`](/reference/telegram/functions/contacts/import-contact-token/), [`contacts.importNoPaidMessagesToken()`](/reference/telegram/functions/contacts/import-no-paid-messages-token/), [`messages.getFutureChatCreatorAfterLeave()`](/reference/telegram/functions/messages/get-future-chat-creator-after-leave/), [`users.getUsers()`](/reference/telegram/functions/users/get-users/)

## Availability evidence

- business supported
- user only

[Schema sources](/reference/telegram/#provenance)
