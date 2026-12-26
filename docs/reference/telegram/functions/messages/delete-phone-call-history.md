---
title: "messages.deletePhoneCallHistory"
description: "Telegram function messages.deletePhoneCallHistory() returning messages.AffectedFoundMessages."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.deletePhoneCallHistory"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf9cbe409"
---

## Signature

```tl
messages.deletePhoneCallHistory#f9cbe409 flags:# revoke:flags.0?true = messages.AffectedFoundMessages;
```

## Result type

`messages.AffectedFoundMessages`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| revoke | flags.0?true | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| revoke | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import MessagesDeletePhoneCallHistory
```

Public access: `miniproto.raw.functions.MessagesDeletePhoneCallHistory`.

## Result family

[`messages.AffectedFoundMessages`](/reference/telegram/types/results/messages-affected-found-messages/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.AffectedFoundMessages`](/reference/telegram/types/results/messages-affected-found-messages/)
Known selected constructors: [`messages.affectedFoundMessages`](/reference/telegram/types/messages/affected-found-messages/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
