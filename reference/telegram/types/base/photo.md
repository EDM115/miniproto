# photo

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/photo/

## Signature

```tl
photo#fb197a65 flags:# has_stickers:flags.0?true id:long access_hash:long file_reference:bytes date:int sizes:Vector<PhotoSize> video_sizes:flags.1?Vector<VideoSize> dc_id:int = Photo;
```

## Result type

`Photo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| has_stickers | flags.0?true | flags.0 | — |  |
| id | long | — | — |  |
| access_hash | long | — | — |  |
| file_reference | bytes | — | — |  |
| date | int | — | — |  |
| sizes | Vector<PhotoSize> | — | — |  |
| video_sizes | flags.1?Vector<VideoSize> | flags.1 | — |  |
| dc_id | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| has_stickers | 0 | Controlled by `flags`; present when this bit is set. |
| video_sizes | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import Photo
```

Public access: `miniproto.raw.types.Photo`.

## Result family

[`Photo`](https://edm115.github.io/miniproto/reference/telegram/types/results/photo.md)

## Relationships

- Result family: [`Photo`](https://edm115.github.io/miniproto/reference/telegram/types/results/photo.md)
- Related constructors: [`photoEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/photo-empty.md)
- Accepted by: [`botApp`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-app.md), [`botInfo`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-info.md), [`botInlineMediaResult`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-media-result.md), [`channelAdminLogEventActionChangePhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-change-photo.md), [`channelFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-full.md), [`chatFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-full.md), [`chatInvite`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-invite.md), [`communityFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/community-full.md), [`game`](https://edm115.github.io/miniproto/reference/telegram/types/base/game.md), [`messageActionChatEditPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-chat-edit-photo.md), [`messageActionSuggestProfilePhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-suggest-profile-photo.md), [`messageMediaDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-document.md), [`messageMediaPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-photo.md), [`page`](https://edm115.github.io/miniproto/reference/telegram/types/base/page.md), [`photos.photo`](https://edm115.github.io/miniproto/reference/telegram/types/photos/photo.md), [`photos.photos`](https://edm115.github.io/miniproto/reference/telegram/types/photos/photos.md), [`photos.photosSlice`](https://edm115.github.io/miniproto/reference/telegram/types/photos/photos-slice.md), [`requestedPeerChannel`](https://edm115.github.io/miniproto/reference/telegram/types/base/requested-peer-channel.md), [`requestedPeerChat`](https://edm115.github.io/miniproto/reference/telegram/types/base/requested-peer-chat.md), [`requestedPeerUser`](https://edm115.github.io/miniproto/reference/telegram/types/base/requested-peer-user.md), [`richMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/rich-message.md), [`sponsoredMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/sponsored-message.md), [`storyAlbum`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-album.md), [`userFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-full.md), [`webPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
