---
title: "messages.getDefaultTagReactions"
description: "Telegram function messages.getDefaultTagReactions() returning messages.Reactions."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getDefaultTagReactions"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xbdf93428"
---

## Signature

```tl
messages.getDefaultTagReactions#bdf93428 hash:long = messages.Reactions;
```

## Result type

`messages.Reactions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetDefaultTagReactions
```

Public access: `miniproto.raw.functions.MessagesGetDefaultTagReactions`.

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

[`messages.getRecentReactions()`](/reference/telegram/functions/messages/get-recent-reactions/), [`messages.getTopReactions()`](/reference/telegram/functions/messages/get-top-reactions/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
