# chatPhoto

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/chat-photo/

## Signature

```tl
chatPhoto#1c6e1c11 flags:# has_video:flags.0?true photo_id:long stripped_thumb:flags.1?bytes dc_id:int = ChatPhoto;
```

## Result type

`ChatPhoto`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| has_video | flags.0?true | flags.0 | — |  |
| photo_id | long | — | — |  |
| stripped_thumb | flags.1?bytes | flags.1 | — |  |
| dc_id | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| has_video | 0 | Controlled by `flags`; present when this bit is set. |
| stripped_thumb | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ChatPhoto
```

Public access: `miniproto.raw.types.ChatPhoto`.

## Result family

[`ChatPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-photo.md)

## Relationships

- Result family: [`ChatPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-photo.md)
- Related constructors: [`chatPhotoEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-photo-empty.md)
- Accepted by: [`channel`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel.md), [`chat`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat.md), [`community`](https://edm115.github.io/miniproto/reference/telegram/types/base/community.md), [`folder`](https://edm115.github.io/miniproto/reference/telegram/types/base/folder.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
