---
title: "poll"
description: "Telegram type poll returning Poll."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "poll"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x966e2dbf"
---

## Signature

```tl
poll#966e2dbf id:long flags:# closed:flags.0?true public_voters:flags.1?true multiple_choice:flags.2?true quiz:flags.3?true open_answers:flags.6?true revoting_disabled:flags.7?true shuffle_answers:flags.8?true hide_results_until_close:flags.9?true creator:flags.10?true subscribers_only:flags.11?true question:TextWithEntities answers:Vector<PollAnswer> close_period:flags.4?int close_date:flags.5?int countries_iso2:flags.12?Vector<string> hash:long = Poll;
```

## Result type

`Poll`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| flags | # | flag word | — |  |
| closed | flags.0?true | flags.0 | — |  |
| public_voters | flags.1?true | flags.1 | — |  |
| multiple_choice | flags.2?true | flags.2 | — |  |
| quiz | flags.3?true | flags.3 | — |  |
| open_answers | flags.6?true | flags.6 | — |  |
| revoting_disabled | flags.7?true | flags.7 | — |  |
| shuffle_answers | flags.8?true | flags.8 | — |  |
| hide_results_until_close | flags.9?true | flags.9 | — |  |
| creator | flags.10?true | flags.10 | — |  |
| subscribers_only | flags.11?true | flags.11 | — |  |
| question | TextWithEntities | — | — |  |
| answers | Vector<PollAnswer> | — | — |  |
| close_period | flags.4?int | flags.4 | — |  |
| close_date | flags.5?int | flags.5 | — |  |
| countries_iso2 | flags.12?Vector<string> | flags.12 | — |  |
| hash | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| closed | 0 | Controlled by `flags`; present when this bit is set. |
| public_voters | 1 | Controlled by `flags`; present when this bit is set. |
| multiple_choice | 2 | Controlled by `flags`; present when this bit is set. |
| quiz | 3 | Controlled by `flags`; present when this bit is set. |
| open_answers | 6 | Controlled by `flags`; present when this bit is set. |
| revoting_disabled | 7 | Controlled by `flags`; present when this bit is set. |
| shuffle_answers | 8 | Controlled by `flags`; present when this bit is set. |
| hide_results_until_close | 9 | Controlled by `flags`; present when this bit is set. |
| creator | 10 | Controlled by `flags`; present when this bit is set. |
| subscribers_only | 11 | Controlled by `flags`; present when this bit is set. |
| close_period | 4 | Controlled by `flags`; present when this bit is set. |
| close_date | 5 | Controlled by `flags`; present when this bit is set. |
| countries_iso2 | 12 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import Poll
```

Public access: `miniproto.raw.types.Poll`.

## Result family

[`Poll`](/reference/telegram/types/results/poll/)

## Relationships

- Result family: [`Poll`](/reference/telegram/types/results/poll/)
- Accepted by: [`inputMediaPoll`](/reference/telegram/types/base/input-media-poll/), [`messageMediaPoll`](/reference/telegram/types/base/message-media-poll/), [`updateMessagePoll`](/reference/telegram/types/base/update-message-poll/)

[Schema sources](/reference/telegram/#provenance)
