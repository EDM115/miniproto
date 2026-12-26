---
title: "recentStory"
description: "Telegram type recentStory returning RecentStory."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "recentStory"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x711d692d"
---

## Signature

```tl
recentStory#711d692d flags:# live:flags.0?true max_id:flags.1?int = RecentStory;
```

## Result type

`RecentStory`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| live | flags.0?true | flags.0 | — |  |
| max_id | flags.1?int | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| live | 0 | Controlled by `flags`; present when this bit is set. |
| max_id | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import RecentStory
```

Public access: `miniproto.raw.types.RecentStory`.

## Result family

[`RecentStory`](/reference/telegram/types/results/recent-story/)

## Relationships

- Result family: [`RecentStory`](/reference/telegram/types/results/recent-story/)
- Accepted by: [`channel`](/reference/telegram/types/base/channel/), [`user`](/reference/telegram/types/base/user/)
- Returned by: [`stories.getPeerMaxIDs()`](/reference/telegram/functions/stories/get-peer-max-ids/)

[Schema sources](/reference/telegram/#provenance)
