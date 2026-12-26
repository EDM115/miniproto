---
title: "updates.differenceSlice"
description: "Telegram type updates.differenceSlice returning updates.Difference."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "updates.differenceSlice"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "updates"
layer: 238
schema_source: "tdlib"
constructor_id: "0x07c52f53"
---

## Signature

```tl
updates.differenceSlice#07c52f53 flags:# topics:flags.0?Vector<ForumTopic> new_messages:Vector<Message> new_encrypted_messages:Vector<EncryptedMessage> other_updates:Vector<Update> chats:Vector<Chat> users:Vector<User> intermediate_state:updates.State = updates.Difference;
```

## Result type

`updates.Difference`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| topics | flags.0?Vector<ForumTopic> | flags.0 | — |  |
| new_messages | Vector<Message> | — | — |  |
| new_encrypted_messages | Vector<EncryptedMessage> | — | — |  |
| other_updates | Vector<Update> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |
| intermediate_state | updates.State | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| topics | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import UpdatesDifferenceSlice
```

Public access: `miniproto.raw.types.UpdatesDifferenceSlice`.

## Result family

[`updates.Difference`](/reference/telegram/types/results/updates-difference/)

## Relationships

- Result family: [`updates.Difference`](/reference/telegram/types/results/updates-difference/)
- Related constructors: [`updates.difference`](/reference/telegram/types/updates/difference/), [`updates.differenceEmpty`](/reference/telegram/types/updates/difference-empty/), [`updates.differenceTooLong`](/reference/telegram/types/updates/difference-too-long/)
- Returned by: [`updates.getDifference()`](/reference/telegram/functions/updates/get-difference/)

[Schema sources](/reference/telegram/#provenance)
