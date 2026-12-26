# feedSourcesSettings

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/feed-sources-settings/

## Signature

```tl
feedSourcesSettings#13e71cbc flags:# exclude_archive:flags.0?true filter_ids:flags.1?Vector<int> = FeedSourcesSettings;
```

## Result type

`FeedSourcesSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| exclude_archive | flags.0?true | flags.0 | — |  |
| filter_ids | flags.1?Vector<int> | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| exclude_archive | 0 | Controlled by `flags`; present when this bit is set. |
| filter_ids | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import FeedSourcesSettings
```

Public access: `miniproto.raw.types.FeedSourcesSettings`.

## Result family

[`FeedSourcesSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-sources-settings.md)

## Relationships

- Result family: [`FeedSourcesSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-sources-settings.md)
- Accepted by: [`feed.getFeed()`](https://edm115.github.io/miniproto/reference/telegram/functions/feed/get-feed.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
