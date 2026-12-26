# messages.getAvailableReactions()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-available-reactions/

## Signature

```tl
messages.getAvailableReactions#18dea0ac hash:int = messages.AvailableReactions;
```

## Result type

`messages.AvailableReactions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetAvailableReactions
```

Public access: `miniproto.raw.functions.MessagesGetAvailableReactions`.

## Result family

[`messages.AvailableReactions`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-available-reactions.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.AvailableReactions`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-available-reactions.md)
Known selected constructors: [`messages.availableReactions`](https://edm115.github.io/miniproto/reference/telegram/types/messages/available-reactions.md), [`messages.availableReactionsNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/available-reactions-not-modified.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
