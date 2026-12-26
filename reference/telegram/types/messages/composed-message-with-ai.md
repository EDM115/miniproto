# messages.composedMessageWithAI

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/composed-message-with-ai/

## Signature

```tl
messages.composedMessageWithAI#90d7adfa flags:# result_text:TextWithEntities diff_text:flags.0?TextWithEntities = messages.ComposedMessageWithAI;
```

## Result type

`messages.ComposedMessageWithAI`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| result_text | TextWithEntities | — | — |  |
| diff_text | flags.0?TextWithEntities | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| diff_text | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesComposedMessageWithAI
```

Public access: `miniproto.raw.types.MessagesComposedMessageWithAI`.

## Result family

[`messages.ComposedMessageWithAI`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-composed-message-with-ai.md)

## Relationships

- Result family: [`messages.ComposedMessageWithAI`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-composed-message-with-ai.md)
- Returned by: [`messages.composeMessageWithAI()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/compose-message-with-ai.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
