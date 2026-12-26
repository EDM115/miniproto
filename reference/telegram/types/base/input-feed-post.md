# inputFeedPost

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-feed-post/

## Signature

```tl
inputFeedPost#86083459 peer:InputPeer msg_id:int = InputFeedPost;
```

## Result type

`InputFeedPost`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | InputPeer | — | — |  |
| msg_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputFeedPost
```

Public access: `miniproto.raw.types.InputFeedPost`.

## Result family

[`InputFeedPost`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-feed-post.md)

## Relationships

- Result family: [`InputFeedPost`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-feed-post.md)
- Related constructors: [`inputFeedPostText`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-feed-post-text.md)
- Accepted by: [`feed.translatePosts()`](https://edm115.github.io/miniproto/reference/telegram/functions/feed/translate-posts.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
