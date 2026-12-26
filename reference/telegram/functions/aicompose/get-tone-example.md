# aicompose.getToneExample()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/get-tone-example/

## Signature

```tl
aicompose.getToneExample#d1b4ab14 tone:InputAiComposeTone num:int = AiComposeToneExample;
```

## Result type

`AiComposeToneExample`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| tone | InputAiComposeTone | — | — |  |
| num | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AicomposeGetToneExample
```

Public access: `miniproto.raw.functions.AicomposeGetToneExample`.

## Result family

[`AiComposeToneExample`](https://edm115.github.io/miniproto/reference/telegram/types/results/ai-compose-tone-example.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`AICOMPOSE_TONE_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/aicompose-tone-invalid.md) | The specified tone is invalid. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputAiComposeTone`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-ai-compose-tone.md)
Known selected constructors: [`inputAiComposeToneDefault`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-ai-compose-tone-default.md), [`inputAiComposeToneID`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-ai-compose-tone-id.md), [`inputAiComposeToneSingleUse`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-ai-compose-tone-single-use.md), [`inputAiComposeToneSlug`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-ai-compose-tone-slug.md)

## Returned types

[`AiComposeToneExample`](https://edm115.github.io/miniproto/reference/telegram/types/results/ai-compose-tone-example.md)
Known selected constructors: [`aiComposeToneExample`](https://edm115.github.io/miniproto/reference/telegram/types/base/ai-compose-tone-example.md)

## Related methods

[`aicompose.deleteTone()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/delete-tone.md), [`aicompose.getTone()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/get-tone.md), [`aicompose.saveTone()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/save-tone.md), [`aicompose.updateTone()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/update-tone.md), [`messages.composeMessageWithAI()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/compose-message-with-ai.md), [`messages.composeRichMessageWithAI()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/compose-rich-message-with-ai.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
