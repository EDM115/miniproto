---
title: "messages.affectedHistory"
description: "Telegram type messages.affectedHistory returning messages.AffectedHistory."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.affectedHistory"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb45c69d1"
---

## Signature

```tl
messages.affectedHistory#b45c69d1 pts:int pts_count:int offset:int = messages.AffectedHistory;
```

## Result type

`messages.AffectedHistory`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| pts | int | — | — |  |
| pts_count | int | — | — |  |
| offset | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesAffectedHistory
```

Public access: `miniproto.raw.types.MessagesAffectedHistory`.

## Result family

[`messages.AffectedHistory`](/reference/telegram/types/results/messages-affected-history/)

## Relationships

- Result family: [`messages.AffectedHistory`](/reference/telegram/types/results/messages-affected-history/)
- Returned by: [`channels.deleteParticipantHistory()`](/reference/telegram/functions/channels/delete-participant-history/), [`messages.deleteHistory()`](/reference/telegram/functions/messages/delete-history/), [`messages.deleteSavedHistory()`](/reference/telegram/functions/messages/delete-saved-history/), [`messages.deleteTopicHistory()`](/reference/telegram/functions/messages/delete-topic-history/), [`messages.readMentions()`](/reference/telegram/functions/messages/read-mentions/), [`messages.readPollVotes()`](/reference/telegram/functions/messages/read-poll-votes/), [`messages.readReactions()`](/reference/telegram/functions/messages/read-reactions/), [`messages.unpinAllMessages()`](/reference/telegram/functions/messages/unpin-all-messages/)

[Schema sources](/reference/telegram/#provenance)
