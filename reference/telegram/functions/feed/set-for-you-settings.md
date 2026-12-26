# feed.setForYouSettings()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/feed/set-for-you-settings/

## Signature

```tl
feed.setForYouSettings#de270467 flags:# translate_to_lang:flags.0?string do_not_translate_langs:flags.1?Vector<string> = FeedSettings;
```

## Result type

`FeedSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| translate_to_lang | flags.0?string | flags.0 | — |  |
| do_not_translate_langs | flags.1?Vector<string> | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| translate_to_lang | 0 | Controlled by `flags`; present when this bit is set. |
| do_not_translate_langs | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import FeedSetForYouSettings
```

Public access: `miniproto.raw.functions.FeedSetForYouSettings`.

## Result family

[`FeedSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-settings.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`FeedSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-settings.md)
Known selected constructors: [`feedSettings`](https://edm115.github.io/miniproto/reference/telegram/types/base/feed-settings.md)

## Related methods

[`feed.getSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/feed/get-settings.md), [`feed.setExpandedView()`](https://edm115.github.io/miniproto/reference/telegram/functions/feed/set-expanded-view.md), [`feed.setSelectedTab()`](https://edm115.github.io/miniproto/reference/telegram/functions/feed/set-selected-tab.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
