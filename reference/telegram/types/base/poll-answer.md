# pollAnswer

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/poll-answer/

## Signature

```tl
pollAnswer#4b7d786a flags:# text:TextWithEntities option:bytes media:flags.0?MessageMedia added_by:flags.1?Peer date:flags.1?int = PollAnswer;
```

## Result type

`PollAnswer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| text | TextWithEntities | — | — |  |
| option | bytes | — | — |  |
| media | flags.0?MessageMedia | flags.0 | — |  |
| added_by | flags.1?Peer | flags.1 | — |  |
| date | flags.1?int | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| media | 0 | Controlled by `flags`; present when this bit is set. |
| added_by | 1 | Controlled by `flags`; present when this bit is set. |
| date | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PollAnswer
```

Public access: `miniproto.raw.types.PollAnswer`.

## Result family

[`PollAnswer`](https://edm115.github.io/miniproto/reference/telegram/types/results/poll-answer.md)

## Relationships

- Result family: [`PollAnswer`](https://edm115.github.io/miniproto/reference/telegram/types/results/poll-answer.md)
- Related constructors: [`inputPollAnswer`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-poll-answer.md)
- Accepted by: [`messages.addPollAnswer()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/add-poll-answer.md), [`messageActionPollAppendAnswer`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-poll-append-answer.md), [`messageActionPollDeleteAnswer`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-poll-delete-answer.md), [`poll`](https://edm115.github.io/miniproto/reference/telegram/types/base/poll.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
