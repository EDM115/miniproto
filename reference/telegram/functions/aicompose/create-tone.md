# aicompose.createTone()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/create-tone/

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

[`AiComposeTone`](https://edm115.github.io/miniproto/reference/telegram/types/results/ai-compose-tone.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`AICOMPOSE_TONE_TITLE_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/aicompose-tone-title-invalid.md) | The specified tone title is invalid. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`AiComposeTone`](https://edm115.github.io/miniproto/reference/telegram/types/results/ai-compose-tone.md)
Known selected constructors: [`aiComposeTone`](https://edm115.github.io/miniproto/reference/telegram/types/base/ai-compose-tone.md), [`aiComposeToneDefault`](https://edm115.github.io/miniproto/reference/telegram/types/base/ai-compose-tone-default.md)

## Related methods

[`aicompose.updateTone()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/update-tone.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
