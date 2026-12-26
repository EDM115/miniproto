---
title: "messages.getAttachedStickers"
description: "Telegram function messages.getAttachedStickers() returning Vector<StickerSetCovered>."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getAttachedStickers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xcc5b67cc"
---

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

[`StickerSetCovered`](/reference/telegram/types/results/sticker-set-covered/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`MEDIA_EMPTY`](/reference/telegram/errors/media-empty/) | The provided media object is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputStickeredMedia`](/reference/telegram/types/results/input-stickered-media/)
Known selected constructors: [`inputStickeredMediaDocument`](/reference/telegram/types/base/input-stickered-media-document/), [`inputStickeredMediaPhoto`](/reference/telegram/types/base/input-stickered-media-photo/)

## Returned types

[`StickerSetCovered`](/reference/telegram/types/results/sticker-set-covered/)
Known selected constructors: [`stickerSetCovered`](/reference/telegram/types/base/sticker-set-covered/), [`stickerSetFullCovered`](/reference/telegram/types/base/sticker-set-full-covered/), [`stickerSetMultiCovered`](/reference/telegram/types/base/sticker-set-multi-covered/), [`stickerSetNoCovered`](/reference/telegram/types/base/sticker-set-no-covered/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
