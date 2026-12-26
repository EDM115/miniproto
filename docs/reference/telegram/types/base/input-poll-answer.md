---
title: "inputPollAnswer"
description: "Telegram type inputPollAnswer returning PollAnswer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputPollAnswer"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x199fed96"
---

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

[`PollAnswer`](/reference/telegram/types/results/poll-answer/)

## Relationships

- Result family: [`PollAnswer`](/reference/telegram/types/results/poll-answer/)
- Related constructors: [`pollAnswer`](/reference/telegram/types/base/poll-answer/)
- Accepted by: [`messages.addPollAnswer()`](/reference/telegram/functions/messages/add-poll-answer/), [`messageActionPollAppendAnswer`](/reference/telegram/types/base/message-action-poll-append-answer/), [`messageActionPollDeleteAnswer`](/reference/telegram/types/base/message-action-poll-delete-answer/), [`poll`](/reference/telegram/types/base/poll/)

[Schema sources](/reference/telegram/#provenance)
