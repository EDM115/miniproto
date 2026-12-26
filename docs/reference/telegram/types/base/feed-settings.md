---
title: "feedSettings"
description: "Telegram type feedSettings returning FeedSettings."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "feedSettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x721251fe"
---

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

[`FeedSettings`](/reference/telegram/types/results/feed-settings/)

## Relationships

- Result family: [`FeedSettings`](/reference/telegram/types/results/feed-settings/)
- Accepted by: [`feed.feedMessages`](/reference/telegram/types/feed/feed-messages/), [`feed.feedMessagesNotModified`](/reference/telegram/types/feed/feed-messages-not-modified/), [`updateForYouSettings`](/reference/telegram/types/base/update-for-you-settings/)
- Returned by: [`feed.getSettings()`](/reference/telegram/functions/feed/get-settings/), [`feed.setExpandedView()`](/reference/telegram/functions/feed/set-expanded-view/), [`feed.setForYouSettings()`](/reference/telegram/functions/feed/set-for-you-settings/), [`feed.setSelectedTab()`](/reference/telegram/functions/feed/set-selected-tab/)

[Schema sources](/reference/telegram/#provenance)
