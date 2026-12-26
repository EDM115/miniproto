# inputPollAnswer

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-poll-answer/

## Signature

```tl
inputPollAnswer#199fed96 flags:# text:TextWithEntities media:flags.0?InputMedia = PollAnswer;
```

## Result type

`PollAnswer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| text | TextWithEntities | — | — |  |
| media | flags.0?InputMedia | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| media | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputPollAnswer
```

Public access: `miniproto.raw.types.InputPollAnswer`.

## Result family

[`PollAnswer`](https://edm115.github.io/miniproto/reference/telegram/types/results/poll-answer.md)

## Relationships

- Result family: [`PollAnswer`](https://edm115.github.io/miniproto/reference/telegram/types/results/poll-answer.md)
- Related constructors: [`pollAnswer`](https://edm115.github.io/miniproto/reference/telegram/types/base/poll-answer.md)
- Accepted by: [`messages.addPollAnswer()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/add-poll-answer.md), [`messageActionPollAppendAnswer`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-poll-append-answer.md), [`messageActionPollDeleteAnswer`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-poll-delete-answer.md), [`poll`](https://edm115.github.io/miniproto/reference/telegram/types/base/poll.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
