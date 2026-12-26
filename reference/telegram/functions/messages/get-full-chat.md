# messages.getFullChat()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-full-chat/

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

[`messages.ChatFull`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-chat-full.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CHAT_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/chat-id-invalid.md) | The provided chat id is invalid. |
| 400 | [`PEER_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/peer-id-invalid.md) | The provided peer id is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.ChatFull`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-chat-full.md)
Known selected constructors: [`messages.chatFull`](https://edm115.github.io/miniproto/reference/telegram/types/messages/chat-full.md)

## Related methods

[`channels.getFullChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-full-channel.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
