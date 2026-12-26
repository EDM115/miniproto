---
title: "aicompose.createTone"
description: "Telegram function aicompose.createTone() returning AiComposeTone."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "aicompose.createTone"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "aicompose"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4aa83913"
---

## Signature

```tl
aicompose.createTone#4aa83913 flags:# display_author:flags.0?true emoji_id:long title:string prompt:string = AiComposeTone;
```

## Result type

`AiComposeTone`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| display_author | flags.0?true | flags.0 | — |  |
| emoji_id | long | — | — |  |
| title | string | — | — |  |
| prompt | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| display_author | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import AicomposeCreateTone
```

Public access: `miniproto.raw.functions.AicomposeCreateTone`.

## Result family

[`AiComposeTone`](/reference/telegram/types/results/ai-compose-tone/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`AICOMPOSE_TONE_TITLE_INVALID`](/reference/telegram/errors/aicompose-tone-title-invalid/) | The specified tone title is invalid. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`AiComposeTone`](/reference/telegram/types/results/ai-compose-tone/)
Known selected constructors: [`aiComposeTone`](/reference/telegram/types/base/ai-compose-tone/), [`aiComposeToneDefault`](/reference/telegram/types/base/ai-compose-tone-default/)

## Related methods

[`aicompose.updateTone()`](/reference/telegram/functions/aicompose/update-tone/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
