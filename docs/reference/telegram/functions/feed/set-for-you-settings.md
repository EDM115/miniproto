---
title: "feed.setForYouSettings"
description: "Telegram function feed.setForYouSettings() returning FeedSettings."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "feed.setForYouSettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "feed"
layer: 238
schema_source: "tdlib"
constructor_id: "0xde270467"
---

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

[`FeedSettings`](/reference/telegram/types/results/feed-settings/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`FeedSettings`](/reference/telegram/types/results/feed-settings/)
Known selected constructors: [`feedSettings`](/reference/telegram/types/base/feed-settings/)

## Related methods

[`feed.getSettings()`](/reference/telegram/functions/feed/get-settings/), [`feed.setExpandedView()`](/reference/telegram/functions/feed/set-expanded-view/), [`feed.setSelectedTab()`](/reference/telegram/functions/feed/set-selected-tab/)

[Schema sources](/reference/telegram/#provenance)
