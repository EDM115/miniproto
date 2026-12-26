---
title: "messages.getSplitRanges"
description: "Telegram function messages.getSplitRanges() returning Vector<MessageRange>."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getSplitRanges"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x1cff7e08"
---

## Signature

```tl
messages.getSplitRanges#1cff7e08 = Vector<MessageRange>;
```

## Result type

`Vector<MessageRange>`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import MessagesGetSplitRanges
```

Public access: `miniproto.raw.functions.MessagesGetSplitRanges`.

## Result family

[`MessageRange`](/reference/telegram/types/results/message-range/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`MessageRange`](/reference/telegram/types/results/message-range/)
Known selected constructors: [`messageRange`](/reference/telegram/types/base/message-range/)

## Related methods

[`invokeWithMessagesRange()`](/reference/telegram/functions/base/invoke-with-messages-range/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
