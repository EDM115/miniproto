# messages.receivedQueue()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/received-queue/

## Signature

```tl
messages.receivedQueue#55a5bb66 max_qts:int = Vector<long>;
```

## Result type

`Vector<long>`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| max_qts | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesReceivedQueue
```

Public access: `miniproto.raw.functions.MessagesReceivedQueue`.

## Result family

`Vector<long>` (no selected constructor result-family page)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`MAX_QTS_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/max-qts-invalid.md) | The specified max_qts is invalid. |
| 400 | [`MSG_WAIT_FAILED`](https://edm115.github.io/miniproto/reference/telegram/errors/msg-wait-failed.md) | A waiting call returned an error. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 500 | [`MSG_WAIT_FAILED`](https://edm115.github.io/miniproto/reference/telegram/errors/msg-wait-failed-500.md) | A waiting call returned an error. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

No non-primitive type relationships were found.


## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
