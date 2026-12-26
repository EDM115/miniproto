# storyFwdHeader

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/story-fwd-header/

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

[`StoryFwdHeader`](https://edm115.github.io/miniproto/reference/telegram/types/results/story-fwd-header.md)

## Relationships

- Result family: [`StoryFwdHeader`](https://edm115.github.io/miniproto/reference/telegram/types/results/story-fwd-header.md)
- Accepted by: [`storyItem`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-item.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
