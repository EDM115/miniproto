---
title: "messages.readMessageContents"
description: "Telegram function messages.readMessageContents() returning messages.AffectedMessages."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.readMessageContents"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x36a73f77"
---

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

[`messages.AffectedMessages`](/reference/telegram/types/results/messages-affected-messages/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.AffectedMessages`](/reference/telegram/types/results/messages-affected-messages/)
Known selected constructors: [`messages.affectedMessages`](/reference/telegram/types/messages/affected-messages/)

## Related methods

[`channels.deleteMessages()`](/reference/telegram/functions/channels/delete-messages/), [`messages.deleteMessages()`](/reference/telegram/functions/messages/delete-messages/), [`messages.readHistory()`](/reference/telegram/functions/messages/read-history/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
