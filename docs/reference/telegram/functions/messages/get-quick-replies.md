---
title: "messages.getQuickReplies"
description: "Telegram function messages.getQuickReplies() returning messages.QuickReplies."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getQuickReplies"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xd483f2a8"
---

## Signature

```tl
messages.getQuickReplies#d483f2a8 hash:long = messages.QuickReplies;
```

## Result type

`messages.QuickReplies`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetQuickReplies
```

Public access: `miniproto.raw.functions.MessagesGetQuickReplies`.

## Result family

[`messages.QuickReplies`](/reference/telegram/types/results/messages-quick-replies/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.QuickReplies`](/reference/telegram/types/results/messages-quick-replies/)
Known selected constructors: [`messages.quickReplies`](/reference/telegram/types/messages/quick-replies/), [`messages.quickRepliesNotModified`](/reference/telegram/types/messages/quick-replies-not-modified/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
