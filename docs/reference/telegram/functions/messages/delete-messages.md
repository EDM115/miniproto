---
title: "messages.deleteMessages"
description: "Telegram function messages.deleteMessages() returning messages.AffectedMessages."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.deleteMessages"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe58e95d2"
---

## Signature

```tl
messages.deleteMessages#e58e95d2 flags:# revoke:flags.0?true id:Vector<int> = messages.AffectedMessages;
```

## Result type

`messages.AffectedMessages`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| revoke | flags.0?true | flags.0 | — |  |
| id | Vector<int> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| revoke | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import MessagesDeleteMessages
```

Public access: `miniproto.raw.functions.MessagesDeleteMessages`.

## Result family

[`messages.AffectedMessages`](/reference/telegram/types/results/messages-affected-messages/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_INVALID`](/reference/telegram/errors/business-connection-invalid/) | The `connection_id` passed to the wrapping [invokeWithBusinessConnection](https://core.telegram.org/api/business) call is invalid. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`MESSAGE_ID_INVALID`](/reference/telegram/errors/message-id-invalid/) | The provided message id is invalid. |
| 400 | [`SELF_DELETE_RESTRICTED`](/reference/telegram/errors/self-delete-restricted/) | Business bots can't delete messages just for the user, `revoke` **must** be set. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 403 | [`BOT_ACCESS_FORBIDDEN`](/reference/telegram/errors/bot-access-forbidden/) | The specified method *can* be used over a [business connection](https://core.telegram.org/api/bots/connected-business-bots) for some operations, but the specified query attempted an operation that is not allowed over a business connection. |
| 403 | [`MESSAGE_DELETE_FORBIDDEN`](/reference/telegram/errors/message-delete-forbidden/) | You can't delete one of the messages you tried to delete, most likely because it is a service message. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.AffectedMessages`](/reference/telegram/types/results/messages-affected-messages/)
Known selected constructors: [`messages.affectedMessages`](/reference/telegram/types/messages/affected-messages/)

## Related methods

[`channels.deleteMessages()`](/reference/telegram/functions/channels/delete-messages/), [`messages.readHistory()`](/reference/telegram/functions/messages/read-history/), [`messages.readMessageContents()`](/reference/telegram/functions/messages/read-message-contents/)

## Availability evidence

- business supported

[Schema sources](/reference/telegram/#provenance)
