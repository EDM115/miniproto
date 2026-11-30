---
title: "storyFwdHeader"
description: "Telegram type storyFwdHeader returning StoryFwdHeader."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "storyFwdHeader"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xb826e150"
---

## Signature

```tl
storyFwdHeader#b826e150 flags:# modified:flags.3?true from:flags.0?Peer from_name:flags.1?string story_id:flags.2?int = StoryFwdHeader;
```

## Result type

`StoryFwdHeader`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| modified | flags.3?true | flags.3 | — |  |
| from | flags.0?Peer | flags.0 | — |  |
| from_name | flags.1?string | flags.1 | — |  |
| story_id | flags.2?int | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| modified | 3 | Controlled by `flags`; present when this bit is set. |
| from | 0 | Controlled by `flags`; present when this bit is set. |
| from_name | 1 | Controlled by `flags`; present when this bit is set. |
| story_id | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoryFwdHeader
```

Public access: `miniproto.raw.types.StoryFwdHeader`.

## Result family

[`StoryFwdHeader`](/reference/telegram/types/results/story-fwd-header/)

## Relationships

- Result family: [`StoryFwdHeader`](/reference/telegram/types/results/story-fwd-header/)
- Accepted by: [`storyItem`](/reference/telegram/types/base/story-item/)

[Schema sources](/reference/telegram/#provenance)
