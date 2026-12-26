# stories.peerStories

Source: https://edm115.github.io/miniproto/reference/telegram/types/stories/peer-stories/

## Signature

```tl
stories.peerStories#cae68768 stories:PeerStories chats:Vector<Chat> users:Vector<User> = stories.PeerStories;
```

## Result type

`stories.PeerStories`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| stories | PeerStories | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import StoriesPeerStories
```

Public access: `miniproto.raw.types.StoriesPeerStories`.

## Result family

[`stories.PeerStories`](https://edm115.github.io/miniproto/reference/telegram/types/results/stories-peer-stories.md)

## Relationships

- Result family: [`stories.PeerStories`](https://edm115.github.io/miniproto/reference/telegram/types/results/stories-peer-stories.md)
- Returned by: [`stories.getPeerStories()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/get-peer-stories.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
