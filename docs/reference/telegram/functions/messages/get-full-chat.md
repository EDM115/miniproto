---
title: "messages.getFullChat"
description: "Telegram function messages.getFullChat() returning messages.ChatFull."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getFullChat"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xaeb00b34"
---

## Signature

```tl
messages.getFullChat#aeb00b34 chat_id:long = messages.ChatFull;
```

## Result type

`messages.ChatFull`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| chat_id | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetFullChat
```

Public access: `miniproto.raw.functions.MessagesGetFullChat`.

## Result family

[`messages.ChatFull`](/reference/telegram/types/results/messages-chat-full/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CHAT_ID_INVALID`](/reference/telegram/errors/chat-id-invalid/) | The provided chat id is invalid. |
| 400 | [`PEER_ID_INVALID`](/reference/telegram/errors/peer-id-invalid/) | The provided peer id is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.ChatFull`](/reference/telegram/types/results/messages-chat-full/)
Known selected constructors: [`messages.chatFull`](/reference/telegram/types/messages/chat-full/)

## Related methods

[`channels.getFullChannel()`](/reference/telegram/functions/channels/get-full-channel/)

[Schema sources](/reference/telegram/#provenance)
