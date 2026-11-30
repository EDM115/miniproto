---
title: "pollAnswerVoters"
description: "Telegram type pollAnswerVoters returning PollAnswerVoters."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "pollAnswerVoters"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x3645230a"
---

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

[`PollAnswerVoters`](/reference/telegram/types/results/poll-answer-voters/)

## Relationships

- Result family: [`PollAnswerVoters`](/reference/telegram/types/results/poll-answer-voters/)
- Accepted by: [`pollResults`](/reference/telegram/types/base/poll-results/)

[Schema sources](/reference/telegram/#provenance)
