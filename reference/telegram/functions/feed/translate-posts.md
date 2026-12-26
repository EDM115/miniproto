# feed.translatePosts()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/feed/translate-posts/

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

[`messages.TranslatedText`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-translated-text.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

[`InputFeedPost`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-feed-post.md)
Known selected constructors: [`inputFeedPost`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-feed-post.md), [`inputFeedPostText`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-feed-post-text.md)

## Returned types

[`messages.TranslatedText`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-translated-text.md)
Known selected constructors: [`messages.translateResult`](https://edm115.github.io/miniproto/reference/telegram/types/messages/translate-result.md)

## Related methods

[`messages.translateText()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/translate-text.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
