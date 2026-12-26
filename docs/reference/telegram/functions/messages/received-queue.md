---
title: "messages.receivedQueue"
description: "Telegram function messages.receivedQueue() returning Vector<long>."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.receivedQueue"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x55a5bb66"
---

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
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`MAX_QTS_INVALID`](/reference/telegram/errors/max-qts-invalid/) | The specified max_qts is invalid. |
| 400 | [`MSG_WAIT_FAILED`](/reference/telegram/errors/msg-wait-failed/) | A waiting call returned an error. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 500 | [`MSG_WAIT_FAILED`](/reference/telegram/errors/msg-wait-failed-500/) | A waiting call returned an error. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

No non-primitive type relationships were found.


## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
