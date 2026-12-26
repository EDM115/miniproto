# pollAnswerVoters

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/poll-answer-voters/

## Signature

```tl
pollAnswerVoters#3645230a flags:# chosen:flags.0?true correct:flags.1?true option:bytes voters:flags.2?int recent_voters:flags.2?Vector<Peer> = PollAnswerVoters;
```

## Result type

`PollAnswerVoters`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| chosen | flags.0?true | flags.0 | — |  |
| correct | flags.1?true | flags.1 | — |  |
| option | bytes | — | — |  |
| voters | flags.2?int | flags.2 | — |  |
| recent_voters | flags.2?Vector<Peer> | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| chosen | 0 | Controlled by `flags`; present when this bit is set. |
| correct | 1 | Controlled by `flags`; present when this bit is set. |
| voters | 2 | Controlled by `flags`; present when this bit is set. |
| recent_voters | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PollAnswerVoters
```

Public access: `miniproto.raw.types.PollAnswerVoters`.

## Result family

[`PollAnswerVoters`](https://edm115.github.io/miniproto/reference/telegram/types/results/poll-answer-voters.md)

## Relationships

- Result family: [`PollAnswerVoters`](https://edm115.github.io/miniproto/reference/telegram/types/results/poll-answer-voters.md)
- Accepted by: [`pollResults`](https://edm115.github.io/miniproto/reference/telegram/types/base/poll-results.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
