---
title: "storiesStealthMode"
description: "Telegram type storiesStealthMode returning StoriesStealthMode."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "storiesStealthMode"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x712e27fd"
---

## Signature

```tl
storiesStealthMode#712e27fd flags:# active_until_date:flags.0?int cooldown_until_date:flags.1?int = StoriesStealthMode;
```

## Result type

`StoriesStealthMode`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| active_until_date | flags.0?int | flags.0 | — |  |
| cooldown_until_date | flags.1?int | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| active_until_date | 0 | Controlled by `flags`; present when this bit is set. |
| cooldown_until_date | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoriesStealthMode
```

Public access: `miniproto.raw.types.StoriesStealthMode`.

## Result family

[`StoriesStealthMode`](/reference/telegram/types/results/stories-stealth-mode/)

## Relationships

- Result family: [`StoriesStealthMode`](/reference/telegram/types/results/stories-stealth-mode/)
- Accepted by: [`stories.allStories`](/reference/telegram/types/stories/all-stories/), [`stories.allStoriesNotModified`](/reference/telegram/types/stories/all-stories-not-modified/), [`updateStoriesStealthMode`](/reference/telegram/types/base/update-stories-stealth-mode/)

[Schema sources](/reference/telegram/#provenance)
