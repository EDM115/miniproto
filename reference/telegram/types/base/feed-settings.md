# feedSettings

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/feed-settings/

## Signature

```tl
feedSettings#721251fe flags:# exclude_archive:flags.0?true open_added:flags.1?true expanded_view:flags.4?true filter_ids:Vector<int> for_you_translate_to_lang:flags.2?string for_you_do_not_translate_langs:flags.3?Vector<string> = FeedSettings;
```

## Result type

`FeedSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| exclude_archive | flags.0?true | flags.0 | — |  |
| open_added | flags.1?true | flags.1 | — |  |
| expanded_view | flags.4?true | flags.4 | — |  |
| filter_ids | Vector<int> | — | — |  |
| for_you_translate_to_lang | flags.2?string | flags.2 | — |  |
| for_you_do_not_translate_langs | flags.3?Vector<string> | flags.3 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| exclude_archive | 0 | Controlled by `flags`; present when this bit is set. |
| open_added | 1 | Controlled by `flags`; present when this bit is set. |
| expanded_view | 4 | Controlled by `flags`; present when this bit is set. |
| for_you_translate_to_lang | 2 | Controlled by `flags`; present when this bit is set. |
| for_you_do_not_translate_langs | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import FeedSettings
```

Public access: `miniproto.raw.types.FeedSettings`.

## Result family

[`FeedSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-settings.md)

## Relationships

- Result family: [`FeedSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-settings.md)
- Accepted by: [`feed.feedMessages`](https://edm115.github.io/miniproto/reference/telegram/types/feed/feed-messages.md), [`feed.feedMessagesNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/feed/feed-messages-not-modified.md), [`updateForYouSettings`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-for-you-settings.md)
- Returned by: [`feed.getSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/feed/get-settings.md), [`feed.setExpandedView()`](https://edm115.github.io/miniproto/reference/telegram/functions/feed/set-expanded-view.md), [`feed.setForYouSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/feed/set-for-you-settings.md), [`feed.setSelectedTab()`](https://edm115.github.io/miniproto/reference/telegram/functions/feed/set-selected-tab.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
