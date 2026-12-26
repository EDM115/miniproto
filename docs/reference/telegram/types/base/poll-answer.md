---
title: "pollAnswer"
description: "Telegram type pollAnswer returning PollAnswer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "pollAnswer"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4b7d786a"
---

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

[`PollAnswer`](/reference/telegram/types/results/poll-answer/)

## Relationships

- Result family: [`PollAnswer`](/reference/telegram/types/results/poll-answer/)
- Related constructors: [`inputPollAnswer`](/reference/telegram/types/base/input-poll-answer/)
- Accepted by: [`messages.addPollAnswer()`](/reference/telegram/functions/messages/add-poll-answer/), [`messageActionPollAppendAnswer`](/reference/telegram/types/base/message-action-poll-append-answer/), [`messageActionPollDeleteAnswer`](/reference/telegram/types/base/message-action-poll-delete-answer/), [`poll`](/reference/telegram/types/base/poll/)

[Schema sources](/reference/telegram/#provenance)
