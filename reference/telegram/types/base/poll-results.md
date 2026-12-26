# pollResults

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/poll-results/

## Signature

```tl
pollResults#ba7bb15e flags:# min:flags.0?true has_unread_votes:flags.6?true can_view_stats:flags.7?true results:flags.1?Vector<PollAnswerVoters> total_voters:flags.2?int recent_voters:flags.3?Vector<Peer> solution:flags.4?string solution_entities:flags.4?Vector<MessageEntity> solution_media:flags.5?MessageMedia = PollResults;
```

## Result type

`PollResults`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| min | flags.0?true | flags.0 | — |  |
| has_unread_votes | flags.6?true | flags.6 | — |  |
| can_view_stats | flags.7?true | flags.7 | — |  |
| results | flags.1?Vector<PollAnswerVoters> | flags.1 | — |  |
| total_voters | flags.2?int | flags.2 | — |  |
| recent_voters | flags.3?Vector<Peer> | flags.3 | — |  |
| solution | flags.4?string | flags.4 | — |  |
| solution_entities | flags.4?Vector<MessageEntity> | flags.4 | — |  |
| solution_media | flags.5?MessageMedia | flags.5 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| min | 0 | Controlled by `flags`; present when this bit is set. |
| has_unread_votes | 6 | Controlled by `flags`; present when this bit is set. |
| can_view_stats | 7 | Controlled by `flags`; present when this bit is set. |
| results | 1 | Controlled by `flags`; present when this bit is set. |
| total_voters | 2 | Controlled by `flags`; present when this bit is set. |
| recent_voters | 3 | Controlled by `flags`; present when this bit is set. |
| solution | 4 | Controlled by `flags`; present when this bit is set. |
| solution_entities | 4 | Controlled by `flags`; present when this bit is set. |
| solution_media | 5 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PollResults
```

Public access: `miniproto.raw.types.PollResults`.

## Result family

[`PollResults`](https://edm115.github.io/miniproto/reference/telegram/types/results/poll-results.md)

## Relationships

- Result family: [`PollResults`](https://edm115.github.io/miniproto/reference/telegram/types/results/poll-results.md)
- Accepted by: [`messageMediaPoll`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-poll.md), [`updateMessagePoll`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-message-poll.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
