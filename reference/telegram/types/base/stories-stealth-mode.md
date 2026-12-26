# storiesStealthMode

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/stories-stealth-mode/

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

[`StoriesStealthMode`](https://edm115.github.io/miniproto/reference/telegram/types/results/stories-stealth-mode.md)

## Relationships

- Result family: [`StoriesStealthMode`](https://edm115.github.io/miniproto/reference/telegram/types/results/stories-stealth-mode.md)
- Accepted by: [`stories.allStories`](https://edm115.github.io/miniproto/reference/telegram/types/stories/all-stories.md), [`stories.allStoriesNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/stories/all-stories-not-modified.md), [`updateStoriesStealthMode`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-stories-stealth-mode.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
