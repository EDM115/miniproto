---
title: "photo"
description: "Telegram type photo returning Photo."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "photo"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xfb197a65"
---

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

[`Photo`](/reference/telegram/types/results/photo/)

## Relationships

- Result family: [`Photo`](/reference/telegram/types/results/photo/)
- Related constructors: [`photoEmpty`](/reference/telegram/types/base/photo-empty/)
- Accepted by: [`botApp`](/reference/telegram/types/base/bot-app/), [`botInfo`](/reference/telegram/types/base/bot-info/), [`botInlineMediaResult`](/reference/telegram/types/base/bot-inline-media-result/), [`channelAdminLogEventActionChangePhoto`](/reference/telegram/types/base/channel-admin-log-event-action-change-photo/), [`channelFull`](/reference/telegram/types/base/channel-full/), [`chatFull`](/reference/telegram/types/base/chat-full/), [`chatInvite`](/reference/telegram/types/base/chat-invite/), [`communityFull`](/reference/telegram/types/base/community-full/), [`game`](/reference/telegram/types/base/game/), [`messageActionChatEditPhoto`](/reference/telegram/types/base/message-action-chat-edit-photo/), [`messageActionSuggestProfilePhoto`](/reference/telegram/types/base/message-action-suggest-profile-photo/), [`messageMediaDocument`](/reference/telegram/types/base/message-media-document/), [`messageMediaPhoto`](/reference/telegram/types/base/message-media-photo/), [`page`](/reference/telegram/types/base/page/), [`photos.photo`](/reference/telegram/types/photos/photo/), [`photos.photos`](/reference/telegram/types/photos/photos/), [`photos.photosSlice`](/reference/telegram/types/photos/photos-slice/), [`requestedPeerChannel`](/reference/telegram/types/base/requested-peer-channel/), [`requestedPeerChat`](/reference/telegram/types/base/requested-peer-chat/), [`requestedPeerUser`](/reference/telegram/types/base/requested-peer-user/), [`richMessage`](/reference/telegram/types/base/rich-message/), [`sponsoredMessage`](/reference/telegram/types/base/sponsored-message/), [`storyAlbum`](/reference/telegram/types/base/story-album/), [`userFull`](/reference/telegram/types/base/user-full/), [`webPage`](/reference/telegram/types/base/web-page/)

[Schema sources](/reference/telegram/#provenance)
