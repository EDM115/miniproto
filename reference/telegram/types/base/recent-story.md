# recentStory

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/recent-story/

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

[`RecentStory`](https://edm115.github.io/miniproto/reference/telegram/types/results/recent-story.md)

## Relationships

- Result family: [`RecentStory`](https://edm115.github.io/miniproto/reference/telegram/types/results/recent-story.md)
- Accepted by: [`channel`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel.md), [`user`](https://edm115.github.io/miniproto/reference/telegram/types/base/user.md)
- Returned by: [`stories.getPeerMaxIDs()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/get-peer-max-ids.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
