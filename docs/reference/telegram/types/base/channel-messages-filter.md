---
title: "channelMessagesFilter"
description: "Telegram type channelMessagesFilter returning ChannelMessagesFilter."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "channelMessagesFilter"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xcd77d957"
---

## Signature

```tl
channelMessagesFilter#cd77d957 flags:# exclude_new_messages:flags.1?true ranges:Vector<MessageRange> = ChannelMessagesFilter;
```

## Result type

`ChannelMessagesFilter`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| exclude_new_messages | flags.1?true | flags.1 | — |  |
| ranges | Vector<MessageRange> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| exclude_new_messages | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ChannelMessagesFilter
```

Public access: `miniproto.raw.types.ChannelMessagesFilter`.

## Result family

[`ChannelMessagesFilter`](/reference/telegram/types/results/channel-messages-filter/)

## Relationships

- Result family: [`ChannelMessagesFilter`](/reference/telegram/types/results/channel-messages-filter/)
- Related constructors: [`channelMessagesFilterEmpty`](/reference/telegram/types/base/channel-messages-filter-empty/)
- Accepted by: [`updates.getChannelDifference()`](/reference/telegram/functions/updates/get-channel-difference/)

[Schema sources](/reference/telegram/#provenance)
