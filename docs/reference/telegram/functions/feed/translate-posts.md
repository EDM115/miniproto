---
title: "feed.translatePosts"
description: "Telegram function feed.translatePosts() returning messages.TranslatedText."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "feed.translatePosts"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "feed"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe6d7795e"
---

## Signature

```tl
feed.translatePosts#e6d7795e posts:Vector<InputFeedPost> to_lang:string = messages.TranslatedText;
```

## Result type

`messages.TranslatedText`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| posts | Vector<InputFeedPost> | — | — |  |
| to_lang | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import FeedTranslatePosts
```

Public access: `miniproto.raw.functions.FeedTranslatePosts`.

## Result family

[`messages.TranslatedText`](/reference/telegram/types/results/messages-translated-text/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

[`InputFeedPost`](/reference/telegram/types/results/input-feed-post/)
Known selected constructors: [`inputFeedPost`](/reference/telegram/types/base/input-feed-post/), [`inputFeedPostText`](/reference/telegram/types/base/input-feed-post-text/)

## Returned types

[`messages.TranslatedText`](/reference/telegram/types/results/messages-translated-text/)
Known selected constructors: [`messages.translateResult`](/reference/telegram/types/messages/translate-result/)

## Related methods

[`messages.translateText()`](/reference/telegram/functions/messages/translate-text/)

[Schema sources](/reference/telegram/#provenance)
