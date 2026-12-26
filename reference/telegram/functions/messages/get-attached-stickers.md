# messages.getAttachedStickers()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-attached-stickers/

## Signature

```tl
messages.getAttachedStickers#cc5b67cc media:InputStickeredMedia = Vector<StickerSetCovered>;
```

## Result type

`Vector<StickerSetCovered>`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| media | InputStickeredMedia | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetAttachedStickers
```

Public access: `miniproto.raw.functions.MessagesGetAttachedStickers`.

## Result family

[`StickerSetCovered`](https://edm115.github.io/miniproto/reference/telegram/types/results/sticker-set-covered.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`MEDIA_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/media-empty.md) | The provided media object is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputStickeredMedia`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-stickered-media.md)
Known selected constructors: [`inputStickeredMediaDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-stickered-media-document.md), [`inputStickeredMediaPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-stickered-media-photo.md)

## Returned types

[`StickerSetCovered`](https://edm115.github.io/miniproto/reference/telegram/types/results/sticker-set-covered.md)
Known selected constructors: [`stickerSetCovered`](https://edm115.github.io/miniproto/reference/telegram/types/base/sticker-set-covered.md), [`stickerSetFullCovered`](https://edm115.github.io/miniproto/reference/telegram/types/base/sticker-set-full-covered.md), [`stickerSetMultiCovered`](https://edm115.github.io/miniproto/reference/telegram/types/base/sticker-set-multi-covered.md), [`stickerSetNoCovered`](https://edm115.github.io/miniproto/reference/telegram/types/base/sticker-set-no-covered.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
