# messages.readMessageContents()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/read-message-contents/

## Signature

```tl
messages.readMessageContents#36a73f77 id:Vector<int> = messages.AffectedMessages;
```

## Result type

`messages.AffectedMessages`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | Vector<int> | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesReadMessageContents
```

Public access: `miniproto.raw.functions.MessagesReadMessageContents`.

## Result family

[`messages.AffectedMessages`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-affected-messages.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.AffectedMessages`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-affected-messages.md)
Known selected constructors: [`messages.affectedMessages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/affected-messages.md)

## Related methods

[`channels.deleteMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/delete-messages.md), [`messages.deleteMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/delete-messages.md), [`messages.readHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/read-history.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
