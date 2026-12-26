---
title: "updates.channelDifferenceTooLong"
description: "Telegram type updates.channelDifferenceTooLong returning updates.ChannelDifference."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "updates.channelDifferenceTooLong"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "updates"
layer: 238
schema_source: "tdlib"
constructor_id: "0x15b37781"
---

## Signature

```tl
updates.channelDifferenceTooLong#15b37781 flags:# final:flags.0?true timeout:flags.1?int topics:flags.2?Vector<ForumTopic> dialog:Dialog messages:Vector<Message> chats:Vector<Chat> users:Vector<User> = updates.ChannelDifference;
```

## Result type

`updates.ChannelDifference`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| final | flags.0?true | flags.0 | — |  |
| timeout | flags.1?int | flags.1 | — |  |
| topics | flags.2?Vector<ForumTopic> | flags.2 | — |  |
| dialog | Dialog | — | — |  |
| messages | Vector<Message> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| final | 0 | Controlled by `flags`; present when this bit is set. |
| timeout | 1 | Controlled by `flags`; present when this bit is set. |
| topics | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import UpdatesChannelDifferenceTooLong
```

Public access: `miniproto.raw.types.UpdatesChannelDifferenceTooLong`.

## Result family

[`updates.ChannelDifference`](/reference/telegram/types/results/updates-channel-difference/)

## Relationships

- Result family: [`updates.ChannelDifference`](/reference/telegram/types/results/updates-channel-difference/)
- Related constructors: [`updates.channelDifference`](/reference/telegram/types/updates/channel-difference/), [`updates.channelDifferenceEmpty`](/reference/telegram/types/updates/channel-difference-empty/)
- Returned by: [`updates.getChannelDifference()`](/reference/telegram/functions/updates/get-channel-difference/)

[Schema sources](/reference/telegram/#provenance)
