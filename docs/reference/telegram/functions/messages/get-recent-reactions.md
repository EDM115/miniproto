---
title: "messages.getRecentReactions"
description: "Telegram function messages.getRecentReactions() returning messages.Reactions."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getRecentReactions"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x39461db2"
---

## Signature

```tl
messages.getRecentReactions#39461db2 limit:int hash:long = messages.Reactions;
```

## Result type

`messages.Reactions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| limit | int | — | — |  |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetRecentReactions
```

Public access: `miniproto.raw.functions.MessagesGetRecentReactions`.

## Result family

[`messages.Reactions`](/reference/telegram/types/results/messages-reactions/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.Reactions`](/reference/telegram/types/results/messages-reactions/)
Known selected constructors: [`messages.reactions`](/reference/telegram/types/messages/reactions/), [`messages.reactionsNotModified`](/reference/telegram/types/messages/reactions-not-modified/)

## Related methods

[`messages.getDefaultTagReactions()`](/reference/telegram/functions/messages/get-default-tag-reactions/), [`messages.getTopReactions()`](/reference/telegram/functions/messages/get-top-reactions/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
