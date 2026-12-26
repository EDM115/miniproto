---
title: "contacts.importContactToken"
description: "Telegram function contacts.importContactToken() returning User."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "contacts.importContactToken"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "contacts"
layer: 238
schema_source: "tdlib"
constructor_id: "0x13005788"
---

## Signature

```tl
contacts.importContactToken#13005788 token:string = User;
```

## Result type

`User`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| token | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import ContactsImportContactToken
```

Public access: `miniproto.raw.functions.ContactsImportContactToken`.

## Result family

[`User`](/reference/telegram/types/results/user/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`IMPORT_TOKEN_INVALID`](/reference/telegram/errors/import-token-invalid/) | The specified token is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`User`](/reference/telegram/types/results/user/)
Known selected constructors: [`user`](/reference/telegram/types/base/user/), [`userEmpty`](/reference/telegram/types/base/user-empty/)

## Related methods

[`account.changePhone()`](/reference/telegram/functions/account/change-phone/), [`account.updateProfile()`](/reference/telegram/functions/account/update-profile/), [`account.updateUsername()`](/reference/telegram/functions/account/update-username/), [`bots.createBot()`](/reference/telegram/functions/bots/create-bot/), [`bots.getAdminedBots()`](/reference/telegram/functions/bots/get-admined-bots/), [`bots.setBotSettings()`](/reference/telegram/functions/bots/set-bot-settings/), [`channels.getMessageAuthor()`](/reference/telegram/functions/channels/get-message-author/), [`contacts.importNoPaidMessagesToken()`](/reference/telegram/functions/contacts/import-no-paid-messages-token/), [`messages.getFutureChatCreatorAfterLeave()`](/reference/telegram/functions/messages/get-future-chat-creator-after-leave/), [`users.getUsers()`](/reference/telegram/functions/users/get-users/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
