---
title: "updates.channelDifferenceEmpty"
description: "Telegram type updates.channelDifferenceEmpty returning updates.ChannelDifference."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "updates.channelDifferenceEmpty"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "updates"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3e11affb"
---

## Signature

```tl
updates.channelDifferenceEmpty#3e11affb flags:# final:flags.0?true pts:int timeout:flags.1?int = updates.ChannelDifference;
```

## Result type

`updates.ChannelDifference`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| final | flags.0?true | flags.0 | — |  |
| pts | int | — | — |  |
| timeout | flags.1?int | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| final | 0 | Controlled by `flags`; present when this bit is set. |
| timeout | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import UpdatesChannelDifferenceEmpty
```

Public access: `miniproto.raw.types.UpdatesChannelDifferenceEmpty`.

## Result family

[`updates.ChannelDifference`](/reference/telegram/types/results/updates-channel-difference/)

## Relationships

- Result family: [`updates.ChannelDifference`](/reference/telegram/types/results/updates-channel-difference/)
- Related constructors: [`updates.channelDifference`](/reference/telegram/types/updates/channel-difference/), [`updates.channelDifferenceTooLong`](/reference/telegram/types/updates/channel-difference-too-long/)
- Returned by: [`updates.getChannelDifference()`](/reference/telegram/functions/updates/get-channel-difference/)

[Schema sources](/reference/telegram/#provenance)
