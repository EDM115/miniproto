# inputAiComposeStyle

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-ai-compose-style/

## Signature

```tl
inputAiComposeStyle#a82101f0 flags:# emojify:flags.2?true proofread:flags.3?true tone:flags.0?InputAiComposeTone to_lang:flags.1?string = InputAiComposeStyle;
```

## Result type

`InputAiComposeStyle`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| emojify | flags.2?true | flags.2 | — |  |
| proofread | flags.3?true | flags.3 | — |  |
| tone | flags.0?InputAiComposeTone | flags.0 | — |  |
| to_lang | flags.1?string | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| emojify | 2 | Controlled by `flags`; present when this bit is set. |
| proofread | 3 | Controlled by `flags`; present when this bit is set. |
| tone | 0 | Controlled by `flags`; present when this bit is set. |
| to_lang | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputAiComposeStyle
```

Public access: `miniproto.raw.types.InputAiComposeStyle`.

## Result family

[`InputAiComposeStyle`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-ai-compose-style.md)

## Relationships

- Result family: [`InputAiComposeStyle`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-ai-compose-style.md)
- Accepted by: [`aicompose.setChatStyle()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/set-chat-style.md), [`draftMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/draft-message.md), [`draftMessageEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/draft-message-empty.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
