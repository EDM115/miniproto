---
title: "account.getUniqueGiftChatThemes"
description: "Telegram function account.getUniqueGiftChatThemes() returning account.ChatThemes."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.getUniqueGiftChatThemes"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe42ce9c9"
---

## Signature

```tl
account.getUniqueGiftChatThemes#e42ce9c9 offset:string limit:int hash:long = account.ChatThemes;
```

## Result type

`account.ChatThemes`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| offset | string | — | — |  |
| limit | int | — | — |  |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountGetUniqueGiftChatThemes
```

Public access: `miniproto.raw.functions.AccountGetUniqueGiftChatThemes`.

## Result family

[`account.ChatThemes`](/reference/telegram/types/results/account-chat-themes/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`account.ChatThemes`](/reference/telegram/types/results/account-chat-themes/)
Known selected constructors: [`account.chatThemes`](/reference/telegram/types/account/chat-themes/), [`account.chatThemesNotModified`](/reference/telegram/types/account/chat-themes-not-modified/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
