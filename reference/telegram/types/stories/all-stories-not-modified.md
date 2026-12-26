# stories.allStoriesNotModified

Source: https://edm115.github.io/miniproto/reference/telegram/types/stories/all-stories-not-modified/

## Signature

```tl
stories.allStoriesNotModified#1158fe3e flags:# state:string stealth_mode:StoriesStealthMode = stories.AllStories;
```

## Result type

`stories.AllStories`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| state | string | — | — |  |
| stealth_mode | StoriesStealthMode | — | — |  |

## Python binding

```python
from miniproto.raw.types import StoriesAllStoriesNotModified
```

Public access: `miniproto.raw.types.StoriesAllStoriesNotModified`.

## Result family

[`stories.AllStories`](https://edm115.github.io/miniproto/reference/telegram/types/results/stories-all-stories.md)

## Relationships

- Result family: [`stories.AllStories`](https://edm115.github.io/miniproto/reference/telegram/types/results/stories-all-stories.md)
- Related constructors: [`stories.allStories`](https://edm115.github.io/miniproto/reference/telegram/types/stories/all-stories.md)
- Returned by: [`stories.getAllStories()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/get-all-stories.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
