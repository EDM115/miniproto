---
title: "messages.receivedMessages"
description: "Telegram function messages.receivedMessages() returning Vector<ReceivedNotifyMessage>."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.receivedMessages"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x05a954c0"
---

## Signature

```tl
messages.receivedMessages#05a954c0 max_id:int = Vector<ReceivedNotifyMessage>;
```

## Result type

`Vector<ReceivedNotifyMessage>`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| max_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesReceivedMessages
```

Public access: `miniproto.raw.functions.MessagesReceivedMessages`.

## Result family

[`ReceivedNotifyMessage`](/reference/telegram/types/results/received-notify-message/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`ReceivedNotifyMessage`](/reference/telegram/types/results/received-notify-message/)
Known selected constructors: [`receivedNotifyMessage`](/reference/telegram/types/base/received-notify-message/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
