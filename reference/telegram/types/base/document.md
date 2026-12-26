# document

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/document/

## Signature

```tl
document#8fd4c4d8 flags:# id:long access_hash:long file_reference:bytes date:int mime_type:string size:long thumbs:flags.0?Vector<PhotoSize> video_thumbs:flags.1?Vector<VideoSize> dc_id:int attributes:Vector<DocumentAttribute> = Document;
```

## Result type

`Document`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| id | long | — | — |  |
| access_hash | long | — | — |  |
| file_reference | bytes | — | — |  |
| date | int | — | — |  |
| mime_type | string | — | — |  |
| size | long | — | — |  |
| thumbs | flags.0?Vector<PhotoSize> | flags.0 | — |  |
| video_thumbs | flags.1?Vector<VideoSize> | flags.1 | — |  |
| dc_id | int | — | — |  |
| attributes | Vector<DocumentAttribute> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| thumbs | 0 | Controlled by `flags`; present when this bit is set. |
| video_thumbs | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import Document
```

Public access: `miniproto.raw.types.Document`.

## Result family

[`Document`](https://edm115.github.io/miniproto/reference/telegram/types/results/document.md)

## Relationships

- Result family: [`Document`](https://edm115.github.io/miniproto/reference/telegram/types/results/document.md)
- Related constructors: [`documentEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-empty.md)
- Accepted by: [`account.savedRingtoneConverted`](https://edm115.github.io/miniproto/reference/telegram/types/account/saved-ringtone-converted.md), [`account.savedRingtones`](https://edm115.github.io/miniproto/reference/telegram/types/account/saved-ringtones.md), [`attachMenuBotIcon`](https://edm115.github.io/miniproto/reference/telegram/types/base/attach-menu-bot-icon.md), [`availableReaction`](https://edm115.github.io/miniproto/reference/telegram/types/base/available-reaction.md), [`botApp`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-app.md), [`botInfo`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-info.md), [`botInlineMediaResult`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-media-result.md), [`businessIntro`](https://edm115.github.io/miniproto/reference/telegram/types/base/business-intro.md), [`game`](https://edm115.github.io/miniproto/reference/telegram/types/base/game.md), [`help.appUpdate`](https://edm115.github.io/miniproto/reference/telegram/types/help/app-update.md), [`help.premiumPromo`](https://edm115.github.io/miniproto/reference/telegram/types/help/premium-promo.md), [`messageMediaDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-document.md), [`messageMediaPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-photo.md), [`messages.availableEffects`](https://edm115.github.io/miniproto/reference/telegram/types/messages/available-effects.md), [`messages.favedStickers`](https://edm115.github.io/miniproto/reference/telegram/types/messages/faved-stickers.md), [`messages.foundStickers`](https://edm115.github.io/miniproto/reference/telegram/types/messages/found-stickers.md), [`messages.recentStickers`](https://edm115.github.io/miniproto/reference/telegram/types/messages/recent-stickers.md), [`messages.savedGifs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-gifs.md), [`messages.stickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/messages/sticker-set.md), [`messages.stickers`](https://edm115.github.io/miniproto/reference/telegram/types/messages/stickers.md), [`page`](https://edm115.github.io/miniproto/reference/telegram/types/base/page.md), [`richMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/rich-message.md), [`starGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift.md), [`starGiftAttributeModel`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-attribute-model.md), [`starGiftAttributePattern`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-attribute-pattern.md), [`starGiftCollection`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-collection.md), [`stickerSetCovered`](https://edm115.github.io/miniproto/reference/telegram/types/base/sticker-set-covered.md), [`stickerSetFullCovered`](https://edm115.github.io/miniproto/reference/telegram/types/base/sticker-set-full-covered.md), [`stickerSetMultiCovered`](https://edm115.github.io/miniproto/reference/telegram/types/base/sticker-set-multi-covered.md), [`storyAlbum`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-album.md), [`storyItem`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-item.md), [`theme`](https://edm115.github.io/miniproto/reference/telegram/types/base/theme.md), [`transcriptionModel`](https://edm115.github.io/miniproto/reference/telegram/types/base/transcription-model.md), [`userFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-full.md), [`users.savedMusic`](https://edm115.github.io/miniproto/reference/telegram/types/users/saved-music.md), [`voipModel`](https://edm115.github.io/miniproto/reference/telegram/types/base/voip-model.md), [`wallPaper`](https://edm115.github.io/miniproto/reference/telegram/types/base/wall-paper.md), [`webPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page.md), [`webPageAttributeStarGiftCollection`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-star-gift-collection.md), [`webPageAttributeStickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-sticker-set.md), [`webPageAttributeTheme`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-theme.md)
- Returned by: [`account.uploadRingtone()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/upload-ringtone.md), [`account.uploadTheme()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/upload-theme.md), [`messages.getCustomEmojiDocuments()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-custom-emoji-documents.md), [`messages.getDocumentByHash()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-document-by-hash.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
