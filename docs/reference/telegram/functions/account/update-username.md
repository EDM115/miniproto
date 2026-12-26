---
title: "account.updateUsername"
description: "Telegram function account.updateUsername() returning User."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.updateUsername"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3e0bdd7c"
---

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

[`User`](/reference/telegram/types/results/user/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`USERNAME_INVALID`](/reference/telegram/errors/username-invalid/) | The provided username is not valid. |
| 400 | [`USERNAME_NOT_MODIFIED`](/reference/telegram/errors/username-not-modified/) | The username was not modified. |
| 400 | [`USERNAME_OCCUPIED`](/reference/telegram/errors/username-occupied/) | The provided username is already occupied. |
| 400 | [`USERNAME_PURCHASE_AVAILABLE`](/reference/telegram/errors/username-purchase-available/) | The specified username can be purchased on https://fragment.com. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`User`](/reference/telegram/types/results/user/)
Known selected constructors: [`user`](/reference/telegram/types/base/user/), [`userEmpty`](/reference/telegram/types/base/user-empty/)

## Related methods

[`account.changePhone()`](/reference/telegram/functions/account/change-phone/), [`account.updateProfile()`](/reference/telegram/functions/account/update-profile/), [`bots.createBot()`](/reference/telegram/functions/bots/create-bot/), [`bots.getAdminedBots()`](/reference/telegram/functions/bots/get-admined-bots/), [`bots.setBotSettings()`](/reference/telegram/functions/bots/set-bot-settings/), [`channels.getMessageAuthor()`](/reference/telegram/functions/channels/get-message-author/), [`contacts.importContactToken()`](/reference/telegram/functions/contacts/import-contact-token/), [`contacts.importNoPaidMessagesToken()`](/reference/telegram/functions/contacts/import-no-paid-messages-token/), [`messages.getFutureChatCreatorAfterLeave()`](/reference/telegram/functions/messages/get-future-chat-creator-after-leave/), [`users.getUsers()`](/reference/telegram/functions/users/get-users/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
